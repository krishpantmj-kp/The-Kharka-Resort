/**
 * ==========================================================================
 * THE KHARKA RESORT — LUXURY SMOOTH PAGE TRANSITION CONTROLLER
 * Ensures buttery-smooth, seamless page transitions across all routes
 * ==========================================================================
 */

(function () {
  'use strict';

  // Inject or retrieve page transition elements
  let transitionBar = null;
  let transitionVeil = null;

  function setupTransitionDOMElements() {
    if (!document.getElementById('pageTransitionBar')) {
      transitionBar = document.createElement('div');
      transitionBar.id = 'pageTransitionBar';
      document.body.appendChild(transitionBar);
    } else {
      transitionBar = document.getElementById('pageTransitionBar');
    }

    if (!document.querySelector('.page-transition-veil')) {
      transitionVeil = document.createElement('div');
      transitionVeil.className = 'page-transition-veil';
      document.body.appendChild(transitionVeil);
    } else {
      transitionVeil = document.querySelector('.page-transition-veil');
    }
  }

  // Trigger progress bar complete and clean up leaving state
  function finishTransition() {
    if (transitionBar) {
      transitionBar.style.width = '100%';
      transitionBar.classList.add('finish');
      setTimeout(() => {
        transitionBar.classList.remove('loading', 'finish');
        transitionBar.style.width = '0%';
      }, 350);
    }
    document.body.classList.remove('page-is-leaving');
  }

  // Handle link click navigation
  function handleLinkClick(e) {
    // Respect modifier keys (Ctrl+click, Cmd+click, etc.)
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) {
      return;
    }

    // Find the closest anchor tag
    const link = e.target.closest('a');
    if (!link) return;

    const href = link.getAttribute('href');
    if (!href) return;

    // Ignore anchors, JS, tel, mailto, downloads, external tabs
    if (
      href.startsWith('#') ||
      href.startsWith('javascript:') ||
      href.startsWith('mailto:') ||
      href.startsWith('tel:') ||
      link.hasAttribute('download') ||
      link.getAttribute('target') === '_blank' ||
      link.hasAttribute('data-no-transition') ||
      link.closest('.assistant-modal') ||
      link.closest('#tableBookingModal')
    ) {
      return;
    }

    // Check if target is external
    let targetUrl;
    try {
      targetUrl = new URL(link.href, window.location.href);
    } catch (err) {
      return;
    }

    if (targetUrl.origin !== window.location.origin) {
      return; // External site (Facebook, TikTok, WhatsApp, etc.)
    }

    // Same path with #hero or no hash (e.g. clicking the Kharka Resort logo or Home link while on the page)
    if (
      targetUrl.pathname === window.location.pathname &&
      targetUrl.search === window.location.search &&
      (!targetUrl.hash || targetUrl.hash === '#hero' || targetUrl.hash === '#top')
    ) {
      e.preventDefault();

      // Close mobile drawer if open
      const navMenu = document.getElementById('navMenu');
      const navDrawerBackdrop = document.getElementById('navDrawerBackdrop');
      const menuToggle = document.getElementById('menuToggle');
      if (navMenu && navMenu.classList.contains('active')) {
        navMenu.classList.remove('active');
        if (navDrawerBackdrop) navDrawerBackdrop.classList.remove('active');
        if (menuToggle) {
          menuToggle.setAttribute('aria-expanded', 'false');
          const icon = menuToggle.querySelector('.material-symbols-outlined');
          if (icon) icon.textContent = 'menu';
        }
        document.body.style.overflow = '';
      }

      // Smoothly scroll to the hero section (or top of page)
      const heroSection = document.getElementById('hero') || document.querySelector('.editorial-hero');
      if (heroSection) {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      } else {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      if (window.history && window.history.replaceState) {
        window.history.replaceState(null, '', targetUrl.pathname + targetUrl.search + (targetUrl.hash || ''));
      }
      return;
    }

    // Same path with another internal section hash change (e.g. #menu-catalog)
    if (
      targetUrl.pathname === window.location.pathname &&
      targetUrl.search === window.location.search &&
      targetUrl.hash
    ) {
      return; // Internal jump on same page
    }

    // If browser supports native View Transition API for document transitions, let it handle seamlessly
    // otherwise apply our smooth class transitions
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    if (!prefersReducedMotion) {
      e.preventDefault();

      if (transitionBar) {
        transitionBar.classList.remove('finish');
        transitionBar.classList.add('loading');
        transitionBar.style.width = '25%';
        setTimeout(() => {
          if (transitionBar.classList.contains('loading')) {
            transitionBar.style.width = '75%';
          }
        }, 100);
      }

      document.body.classList.add('page-is-leaving');

      // Navigate immediately without artificial delay
      window.location.href = targetUrl.href;

      // Safety fallback: if navigation fails or gets cancelled, restore the page after 4 seconds
      setTimeout(() => {
        finishTransition();
      }, 4000);
    }
  }

  // Initialize
  document.addEventListener('DOMContentLoaded', () => {
    setupTransitionDOMElements();
    document.addEventListener('click', handleLinkClick);

    // Prefetch bottom nav pages on touchstart/mouseenter for instant switching
    const prefetched = new Set();
    document.querySelectorAll('.mobile-bottom-nav a, .nav-link').forEach((link) => {
      const prefetch = () => {
        const href = link.getAttribute('href');
        if (!href || href.startsWith('#') || prefetched.has(href)) return;
        prefetched.add(href);
        const l = document.createElement('link');
        l.rel = 'prefetch';
        l.href = href;
        document.head.appendChild(l);
      };
      link.addEventListener('touchstart', prefetch, { passive: true, once: true });
      link.addEventListener('mouseenter', prefetch, { passive: true, once: true });
    });

    // Initial load shimmer completion
    setTimeout(finishTransition, 80);
  });

  // Handle browser Back / Forward (BFCache restores)
  window.addEventListener('pageshow', (event) => {
    setupTransitionDOMElements();
    finishTransition();
  });

  // Window load completion
  window.addEventListener('load', finishTransition);
})();
