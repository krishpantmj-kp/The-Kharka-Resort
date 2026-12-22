/**
 * ==========================================================================
 * THE KHARKA RESORT — SIGNATURE CINEMATIC ENTRANCE CONTROLLER
 * Nepali Namaste • Village Warmth • Hand-Opening Reveal • Session-Aware
 * ==========================================================================
 */

(function () {
  'use strict';

  const STORAGE_KEY = 'kharka_entrance_viewed_session_v1';

  document.addEventListener('DOMContentLoaded', initCinematicEntrance);

  function initCinematicEntrance() {
    const entranceRoot = document.getElementById('kharkaCinematicEntrance');
    const skipBtn = document.getElementById('entranceSkipBtn');
    const replayBtn = document.getElementById('entranceReplayBtn');

    if (!entranceRoot) return;

    // Check URL parameters for manual force (e.g. ?welcome=1 or ?replay=1)
    const urlParams = new URLSearchParams(window.location.search);
    const forceReplay = urlParams.has('welcome') || urlParams.has('replay');

    // Check accessibility: prefers-reduced-motion
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // Check session storage: only play once per browser session
    const hasViewed = sessionStorage.getItem(STORAGE_KEY);

    if (hasViewed && !forceReplay) {
      // Already seen in this session — bypass immediately
      entranceRoot.style.display = 'none';
      document.body.classList.add('entrance-revealed');
      if (replayBtn) replayBtn.style.display = 'inline-flex';
      setupReplayHandler();
      return;
    }

    // First visit in session — start the cinematic entrance
    playCinematicSequence(entranceRoot, skipBtn, replayBtn, prefersReducedMotion);
  }

  function playCinematicSequence(root, skipBtn, replayBtn, prefersReducedMotion) {
    root.style.display = 'block';
    root.style.opacity = '1';
    root.style.visibility = 'visible';
    document.body.classList.add('entrance-in-progress');
    document.body.classList.remove('entrance-revealed');

    let timeouts = [];

    const schedule = (fn, delay) => {
      const id = setTimeout(fn, delay);
      timeouts.push(id);
      return id;
    };

    function clearAllTimers() {
      timeouts.forEach(clearTimeout);
      timeouts = [];
    }

    function completeEntrance(immediate = false) {
      clearAllTimers();

      if (immediate) {
        root.classList.add('state-opening-begins', 'state-complete');
        root.classList.add('entrance-dismissed');
      } else {
        root.classList.add('state-opening-begins');
        schedule(() => {
          root.classList.add('state-complete');
          schedule(() => {
            root.classList.add('entrance-dismissed');
          }, 400);
        }, 400);
      }

      schedule(() => {
        root.style.display = 'none';
        document.body.classList.remove('entrance-in-progress');
        document.body.classList.add('entrance-revealed');
        sessionStorage.setItem(STORAGE_KEY, 'true');
        if (replayBtn) replayBtn.style.display = 'inline-flex';
        setupReplayHandler();
      }, immediate ? 400 : 700);
    }

    // Skip Button Handler
    if (skipBtn) {
      skipBtn.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        completeEntrance(false);
      });
    }

    // Keyboard Accessibility: Escape key skips entrance
    const keyHandler = (e) => {
      if (e.key === 'Escape') {
        completeEntrance(false);
        window.removeEventListener('keydown', keyHandler);
      }
    };
    window.addEventListener('keydown', keyHandler);

    // If user prefers reduced motion, show short dignified greeting without heavy choreography
    if (prefersReducedMotion) {
      root.classList.add('state-awakening', 'state-namaste-meet');
      schedule(() => {
        completeEntrance(false);
      }, 1600);
      return;
    }

    // ========================================================================
    // CHOREOGRAPHED CINEMATIC TIMELINE (Brisk & Snappy: ~2.8s total)
    // ========================================================================

    const isMobile = window.innerWidth <= 768;
    const tApproach = isMobile ? 350 : 500;
    const tNamaste  = isMobile ? 850 : 1200;
    const tOpen     = isMobile ? 1650 : 2200;
    const tInvite   = isMobile ? 2200 : 2800;
    const tComplete = isMobile ? 2800 : 3600;
    const tDismiss  = isMobile ? 3200 : 4100;

    // 0.0s: Scene 1 & 2 — Darkness & Nature Awakening
    root.classList.add('state-awakening');

    // Scene 3 — Two Hands Approach from sides
    schedule(() => {
      root.classList.add('state-hands-approach');
    }, tApproach);

    // Scene 4 & 5 — Namaste Touch + “नमस्ते” + Warm Golden Dawn Radiance
    schedule(() => {
      root.classList.add('state-namaste-meet');
    }, tNamaste);

    // Scene 6 & 7 — THE HAND-OPENING REVEAL
    schedule(() => {
      root.classList.add('state-opening-begins');
    }, tOpen);

    // Scene 8 & 9 — Cultural Invitation “आउनुहोस्।” & “THE KHARKA RESORT”
    schedule(() => {
      root.classList.add('state-invitation-reveal');
    }, tInvite);

    // Scene 10 — Hands reach perimeter and dissolve seamlessly into homepage
    schedule(() => {
      root.classList.add('state-complete');
    }, tComplete);

    // Final Clean Dismissal
    schedule(() => {
      root.style.display = 'none';
      document.body.classList.remove('entrance-in-progress');
      document.body.classList.add('entrance-revealed');
      sessionStorage.setItem(STORAGE_KEY, 'true');
      if (replayBtn) replayBtn.style.display = 'inline-flex';
      setupReplayHandler();
      window.removeEventListener('keydown', keyHandler);
    }, tDismiss);
  }

  function setupReplayHandler() {
    const replayBtn = document.getElementById('entranceReplayBtn');
    if (!replayBtn || replayBtn.dataset.bound) return;

    replayBtn.dataset.bound = 'true';
    replayBtn.addEventListener('click', () => {
      sessionStorage.removeItem(STORAGE_KEY);
      window.scrollTo({ top: 0, behavior: 'instant' });
      const root = document.getElementById('kharkaCinematicEntrance');
      const skipBtn = document.getElementById('entranceSkipBtn');
      if (root) {
        // Reset classes
        root.className = 'cinematic-entrance-root';
        root.classList.remove('entrance-dismissed', 'state-awakening', 'state-hands-approach', 'state-namaste-meet', 'state-opening-begins', 'state-invitation-reveal', 'state-complete');
        playCinematicSequence(root, skipBtn, replayBtn, false);
      }
    });
  }
})();
