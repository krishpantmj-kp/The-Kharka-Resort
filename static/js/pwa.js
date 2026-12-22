/**
 * The Kharka Resort — Direct Mobile & Desktop PWA Install Controller
 */

(function () {
  'use strict';

  function getDeferredPrompt() {
    return window.__deferredPwaPrompt || null;
  }

  function clearDeferredPrompt() {
    window.__deferredPwaPrompt = null;
  }

  // Also listen in case beforeinstallprompt fires after pwa.js loads
  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    window.__deferredPwaPrompt = e;
    updateInstallButtonState();
  });

  window.addEventListener('kharka:pwa-ready', updateInstallButtonState);

  function isRunningStandalone() {
    return (
      window.matchMedia('(display-mode: standalone)').matches ||
      window.navigator.standalone === true
    );
  }

  function updateInstallButtonState() {
    const installBtnMobile = document.getElementById('pwaInstallBtnMobile');
    if (!installBtnMobile) return;

    if (isRunningStandalone()) {
      installBtnMobile.innerHTML =
        '<span class="material-symbols-outlined" style="font-size:1.15rem; color:#4CAF50;">check_circle</span><span>App Installed</span>';
      installBtnMobile.disabled = true;
    }
  }

  async function triggerNativeInstall(btn) {
    let promptEvent = getDeferredPrompt();

    // If Chrome is still finishing Service Worker registration/manifest validation, wait briefly for beforeinstallprompt
    if (!promptEvent && 'serviceWorker' in navigator) {
      const originalHTML = btn.innerHTML;
      btn.innerHTML =
        '<span class="material-symbols-outlined" style="font-size:1.15rem;">downloading</span><span>Installing Resort App...</span>';

      try {
        const reg = await navigator.serviceWorker.register('/sw.js', {
          scope: '/',
          updateViaCache: 'none'
        });
        await reg.update();
      } catch (e) {}

      // Wait up to 2.5 seconds for Chrome to fire beforeinstallprompt
      promptEvent = await new Promise((resolve) => {
        if (getDeferredPrompt()) return resolve(getDeferredPrompt());
        const onReady = () => {
          window.removeEventListener('kharka:pwa-ready', onReady);
          resolve(getDeferredPrompt());
        };
        window.addEventListener('kharka:pwa-ready', onReady);
        setTimeout(() => {
          window.removeEventListener('kharka:pwa-ready', onReady);
          resolve(getDeferredPrompt());
        }, 2500);
      });

      btn.innerHTML = originalHTML;
    }

    if (promptEvent) {
      promptEvent.prompt();
      const { outcome } = await promptEvent.userChoice;
      console.log('[PWA] User response to native install prompt:', outcome);
      if (outcome === 'accepted') {
        clearDeferredPrompt();
        btn.innerHTML =
          '<span class="material-symbols-outlined" style="font-size:1.15rem; color:#4CAF50;">check_circle</span><span>Installing App...</span>';
      }
      return;
    }

    // Check if the app is already installed on this device via getInstalledRelatedApps
    if ('getInstalledRelatedApps' in navigator) {
      try {
        const relatedApps = await navigator.getInstalledRelatedApps();
        if (relatedApps && relatedApps.length > 0) {
          btn.innerHTML =
            '<span class="material-symbols-outlined" style="font-size:1.15rem; color:#4CAF50;">check_circle</span><span>App Already Installed</span>';
          return;
        }
      } catch (e) {}
    }

    if (isRunningStandalone()) {
      btn.innerHTML =
        '<span class="material-symbols-outlined" style="font-size:1.15rem; color:#4CAF50;">check_circle</span><span>App Installed</span>';
      return;
    }
  }

  document.addEventListener('DOMContentLoaded', () => {
    updateInstallButtonState();

    const installBtnMobile = document.getElementById('pwaInstallBtnMobile');
    if (installBtnMobile) {
      installBtnMobile.addEventListener('click', (e) => {
        e.preventDefault();
        triggerNativeInstall(installBtnMobile);
      });
    }
  });

  window.addEventListener('appinstalled', () => {
    console.log('[PWA] The Kharka Resort App was installed successfully.');
    clearDeferredPrompt();
    const installBtnMobile = document.getElementById('pwaInstallBtnMobile');
    if (installBtnMobile) {
      installBtnMobile.innerHTML =
        '<span class="material-symbols-outlined" style="font-size:1.15rem; color:#4CAF50;">check_circle</span><span>App Installed</span>';
    }
  });
})();
