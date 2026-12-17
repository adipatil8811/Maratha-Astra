import * as THREE from '../vendor/three/three.module.min.js';
import { OrbitControls } from '../vendor/three/OrbitControls.js';
import { GLTFLoader } from '../vendor/three/GLTFLoader.js';

/**
 * Interactive Museum Three.js Viewer for local GLB/GLTF weapon artifacts.
 * Supports 360-degree mouse/touch orbit, zoom in/out, camera reset,
 * auto-rotation toggle, wireframe inspection, and fullscreen resize.
 */
class MuseumGLBViewer {
  constructor(container) {
    this.container = container;
    this.modelUrl = container.dataset.modelUrl;
    this.stageEl = container.closest('.viewer-stage');
    this.loadingEl = this.stageEl ? this.stageEl.querySelector('.viewer-loading') : null;
    this.progressEl = this.stageEl ? this.stageEl.querySelector('.viewer-progress') : null;
    this.isInitialized = false;
    this.isDisposed = false;
    this.isVisible = false;
    this.rafId = null;
    this.wireframeEnabled = false;
    this.modelRoot = null;
    this.initialCameraPos = new THREE.Vector3(0, 0.4, 2.6);
    this.initialTarget = new THREE.Vector3(0, 0, 0);
    this.visibilityHandler = null;
    this.ioObserver = null;

    this.initObserver();
  }

  initObserver() {
    this.visibilityHandler = () => {
      if (document.hidden) {
        this.pauseRender();
      } else if (this.isVisible && this.isInitialized) {
        this.resumeRender();
      }
    };
    document.addEventListener('visibilitychange', this.visibilityHandler);

    if (!('IntersectionObserver' in window)) {
      this.isVisible = true;
      this.init();
      return;
    }
    this.ioObserver = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          this.isVisible = entry.isIntersecting;
          if (entry.isIntersecting) {
            if (!this.isInitialized) {
              this.init();
            } else {
              this.handleResize();
              this.resumeRender();
            }
          } else {
            this.pauseRender();
          }
        }
      },
      { rootMargin: '280px 0px', threshold: 0.01 }
    );
    this.ioObserver.observe(this.container);
  }

  init() {
    if (this.isInitialized || this.isDisposed || !this.modelUrl) return;
    this.isInitialized = true;

    const width = this.container.clientWidth || 720;
    const height = this.container.clientHeight || 480;

    try {
      this.renderer = new THREE.WebGLRenderer({
        antialias: true,
        alpha: true,
        powerPreference: 'high-performance',
      });
    } catch (err) {
      this.showError('WebGL rendering is unavailable in this browser.');
      return;
    }

    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(width, height);
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.25;
    this.container.appendChild(this.renderer.domElement);

    this.scene = new THREE.Scene();

    this.camera = new THREE.PerspectiveCamera(40, width / height, 0.05, 100);
    this.camera.position.copy(this.initialCameraPos);

    const reducedMotion =
      typeof window.matchMedia === 'function' &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.065;
    this.controls.enablePan = true;
    this.controls.enableZoom = true;
    this.controls.minDistance = 0.35;
    this.controls.maxDistance = 12;
    this.controls.autoRotate = !reducedMotion;
    this.controls.autoRotateSpeed = 0.9;

    // Three-point warm museum spotlight setup
    const hemi = new THREE.HemisphereLight(0xf6e6bf, 0x221a11, 1.35);
    this.scene.add(hemi);

    const keyLight = new THREE.DirectionalLight(0xffe6b3, 2.6);
    keyLight.position.set(3.2, 4.5, 3.8);
    this.scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(0xd4af37, 1.8);
    rimLight.position.set(-3.5, 2.2, -3.2);
    this.scene.add(rimLight);

    const fillLight = new THREE.DirectionalLight(0xc2d4f0, 1.15);
    fillLight.position.set(-2.5, -1.5, 2.6);
    this.scene.add(fillLight);

    // Subtle antique bronze museum pedestal ring
    const ringGeo = new THREE.RingGeometry(0.78, 0.82, 64);
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0xd4af37,
      transparent: true,
      opacity: 0.25,
      side: THREE.DoubleSide,
    });
    this.pedestalRing = new THREE.Mesh(ringGeo, ringMat);
    this.pedestalRing.rotation.x = -Math.PI / 2;
    this.pedestalRing.position.y = -0.85;
    this.scene.add(this.pedestalRing);

    this.loadModel();

    this.resizeHandler = () => this.handleResize();
    window.addEventListener('resize', this.resizeHandler);
    document.addEventListener('fullscreenchange', this.resizeHandler);

    if ('ResizeObserver' in window) {
      this.resizeObserver = new ResizeObserver(() => this.handleResize());
      this.resizeObserver.observe(this.container);
    }

    this.animate();
  }

  loadModel() {
    this.clearError();
    if (this.loadingEl) {
      this.loadingEl.classList.remove('is-ready');
      const textEl = this.loadingEl.querySelector('.viewer-loading-text');
      if (textEl) {
        textEl.innerHTML = 'Initializing 3D Specimen <span class="viewer-progress"></span>';
      }
      this.progressEl = this.loadingEl.querySelector('.viewer-progress');
    }

    const loader = new GLTFLoader();
    loader.load(
      this.modelUrl,
      (gltf) => {
        if (this.isDisposed) return;
        this.clearModelRoot();
        this.modelRoot = gltf.scene;

        // Center and normalize scale for consistent museum framing
        const box = new THREE.Box3().setFromObject(this.modelRoot);
        const size = new THREE.Vector3();
        const center = new THREE.Vector3();
        box.getSize(size);
        box.getCenter(center);

        const maxDim = Math.max(size.x, size.y, size.z) || 1;
        const scale = 1.65 / maxDim;
        this.modelRoot.scale.setScalar(scale);

        // Recenter at origin after scaling
        const scaledBox = new THREE.Box3().setFromObject(this.modelRoot);
        const scaledCenter = new THREE.Vector3();
        scaledBox.getCenter(scaledCenter);
        this.modelRoot.position.sub(scaledCenter);

        if (this.pedestalRing) {
          this.pedestalRing.position.y = -(size.y * scale) / 2 - 0.12;
        }

        // Slight diagonal exhibit tilt if tall vertical weapon
        if (size.y > size.x * 1.8) {
          this.modelRoot.rotation.z = -0.18;
        }

        this.scene.add(this.modelRoot);

        // Compute optimal 3/4 camera framing
        const dist = 2.35;
        this.initialCameraPos.set(dist * 0.65, dist * 0.25, dist * 0.9);
        this.initialTarget.set(0, 0, 0);
        this.resetCamera();

        if (this.loadingEl) {
          this.loadingEl.classList.add('is-ready');
        }
      },
      (xhr) => {
        if (this.progressEl && xhr.total) {
          const pct = Math.min(99, Math.round((xhr.loaded / xhr.total) * 100));
          this.progressEl.textContent = `${pct}%`;
        }
      },
      () => {
        this.showError('Unable to load 3D GLB/GLTF asset.');
      }
    );
  }

  clearModelRoot() {
    if (this.modelRoot && this.scene) {
      this.scene.remove(this.modelRoot);
      this.modelRoot = null;
    }
  }

  clearError() {
    if (!this.stageEl) return;
    const prev = this.stageEl.querySelector('.viewer-error-panel');
    if (prev) prev.remove();
  }

  showError(msg) {
    if (this.loadingEl) {
      this.loadingEl.classList.add('is-ready');
    }
    if (!this.stageEl) return;
    this.clearError();

    const panel = document.createElement('div');
    panel.className = 'viewer-error-panel';
    panel.setAttribute('role', 'alert');

    const title = document.createElement('strong');
    title.style.color = 'var(--gold-bright)';
    title.style.fontFamily = 'var(--font-display)';
    title.textContent = '3D Specimen Failed to Load';

    const copy = document.createElement('p');
    copy.style.margin = '0';
    copy.style.maxWidth = '380px';
    copy.style.fontSize = '0.9rem';
    copy.style.color = 'var(--ivory-soft)';
    copy.textContent = msg;

    const retryBtn = document.createElement('button');
    retryBtn.type = 'button';
    retryBtn.className = 'btn-tool';
    retryBtn.textContent = 'Retry 3D Asset';
    retryBtn.addEventListener('click', () => {
      if (!this.renderer) {
        this.isInitialized = false;
        this.init();
      } else {
        this.loadModel();
      }
    });

    panel.appendChild(title);
    panel.appendChild(copy);
    panel.appendChild(retryBtn);
    this.stageEl.appendChild(panel);
  }

  resetCamera() {
    if (!this.camera || !this.controls) return;
    this.camera.position.copy(this.initialCameraPos);
    this.controls.target.copy(this.initialTarget);
    this.controls.update();
  }

  toggleAutoRotate() {
    if (!this.controls) return false;
    this.controls.autoRotate = !this.controls.autoRotate;
    return this.controls.autoRotate;
  }

  zoomStep(factor) {
    if (!this.camera || !this.controls) return;
    const offset = this.camera.position.clone().sub(this.controls.target);
    offset.multiplyScalar(factor);
    const len = offset.length();
    if (len >= this.controls.minDistance && len <= this.controls.maxDistance) {
      this.camera.position.copy(this.controls.target).add(offset);
      this.controls.update();
    }
  }

  toggleWireframe() {
    if (!this.modelRoot) return false;
    this.wireframeEnabled = !this.wireframeEnabled;
    this.modelRoot.traverse((obj) => {
      if (obj.isMesh && obj.material) {
        const mats = Array.isArray(obj.material) ? obj.material : [obj.material];
        mats.forEach((m) => {
          m.wireframe = this.wireframeEnabled;
        });
      }
    });
    return this.wireframeEnabled;
  }

  handleResize() {
    if (!this.renderer || !this.camera || !this.container) return;
    const width = this.container.clientWidth;
    const height = this.container.clientHeight;
    if (!width || !height) return;
    this.camera.aspect = width / height;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(width, height);
  }

  pauseRender() {
    if (this.rafId !== null) {
      cancelAnimationFrame(this.rafId);
      this.rafId = null;
    }
  }

  resumeRender() {
    if (this.isDisposed || this.rafId !== null || document.hidden || !this.isVisible) return;
    this.animate();
  }

  animate() {
    if (this.isDisposed || document.hidden || !this.isVisible) {
      this.rafId = null;
      return;
    }
    this.rafId = requestAnimationFrame(() => this.animate());
    if (this.controls) this.controls.update();
    if (this.renderer && this.scene && this.camera) {
      this.renderer.render(this.scene, this.camera);
    }
  }

  dispose() {
    this.isDisposed = true;
    this.pauseRender();
    if (this.ioObserver) this.ioObserver.disconnect();
    if (this.visibilityHandler) {
      document.removeEventListener('visibilitychange', this.visibilityHandler);
    }
    if (this.resizeHandler) {
      window.removeEventListener('resize', this.resizeHandler);
      document.removeEventListener('fullscreenchange', this.resizeHandler);
    }
    if (this.resizeObserver) this.resizeObserver.disconnect();
    if (this.controls) this.controls.dispose();
    if (this.renderer) {
      this.renderer.dispose();
      if (this.renderer.domElement && this.renderer.domElement.parentNode) {
        this.renderer.domElement.parentNode.removeChild(this.renderer.domElement);
      }
    }
  }
}

const viewerRegistry = new WeakMap();

export function mountAllGLBViewers(scope = document) {
  const nodes = scope.querySelectorAll('[data-glb-viewer]');
  nodes.forEach((el) => {
    if (!viewerRegistry.has(el)) {
      viewerRegistry.set(el, new MuseumGLBViewer(el));
    }
  });
}

export function getGLBViewer(el) {
  return viewerRegistry.get(el) || null;
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', () => mountAllGLBViewers());
} else {
  mountAllGLBViewers();
}
