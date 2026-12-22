/**
 * The Kharka Resort — Client JavaScript & Responsive Interactions
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Menu Left-to-Right Drawer Controller
  const menuToggle = document.getElementById('menuToggle');
  const navMenu = document.getElementById('navMenu');
  const navDrawerBackdrop = document.getElementById('navDrawerBackdrop');
  const drawerCloseBtn = document.getElementById('drawerCloseBtn');

  if (menuToggle && navMenu) {
    const toggleIcon = menuToggle.querySelector('.material-symbols-outlined');
    let savedScrollY = 0;

    function preventBackgroundTouchMove(e) {
      if (!navMenu.contains(e.target)) {
        e.preventDefault();
      }
    }

    function openDrawer() {
      savedScrollY = window.scrollY || window.pageYOffset || 0;
      navMenu.classList.add('active');
      if (navDrawerBackdrop) navDrawerBackdrop.classList.add('active');
      menuToggle.setAttribute('aria-expanded', 'true');
      if (toggleIcon) toggleIcon.textContent = 'close';
      document.addEventListener('touchmove', preventBackgroundTouchMove, { passive: false });
      window.scrollTo(0, savedScrollY);
    }

    function closeDrawer() {
      navMenu.classList.remove('active');
      if (navDrawerBackdrop) navDrawerBackdrop.classList.remove('active');
      menuToggle.setAttribute('aria-expanded', 'false');
      if (toggleIcon) toggleIcon.textContent = 'menu';
      document.removeEventListener('touchmove', preventBackgroundTouchMove);
      document.body.style.overflow = '';
    }

    function handleMenuToggle(e) {
      if (e) e.preventDefault();
      if (navMenu.classList.contains('active')) {
        closeDrawer();
      } else {
        openDrawer();
      }
    }

    menuToggle.addEventListener('click', handleMenuToggle);
    if (drawerCloseBtn) drawerCloseBtn.addEventListener('click', closeDrawer);
    if (navDrawerBackdrop) navDrawerBackdrop.addEventListener('click', closeDrawer);

    // Close menu when clicking navigation links
    navMenu.querySelectorAll('.nav-link').forEach(link => {
      link.addEventListener('click', closeDrawer);
    });

    // Close menu on Escape key
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && navMenu.classList.contains('active')) {
        closeDrawer();
      }
    });
  }

  // 2. Dynamic Inquiry Form Behavior
  const inquiryTypeSelect = document.getElementById('id_inquiry_type');
  const eventTypeGroup = document.getElementById('eventTypeGroup');
  const facilityInterestGroup = document.getElementById('facilityInterestGroup');
  const roomCategoryRow = document.getElementById('roomCategoryRow');

  function adjustFormFields() {
    if (!inquiryTypeSelect) return;
    const val = inquiryTypeSelect.value;
    
    if (val === 'event') {
      if (eventTypeGroup) eventTypeGroup.style.display = 'block';
      if (facilityInterestGroup) facilityInterestGroup.style.display = 'none';
      if (roomCategoryRow) roomCategoryRow.style.display = 'none';
    } else if (val === 'upcoming_facility') {
      if (eventTypeGroup) eventTypeGroup.style.display = 'none';
      if (facilityInterestGroup) facilityInterestGroup.style.display = 'block';
      if (roomCategoryRow) roomCategoryRow.style.display = 'none';
    } else if (val === 'room') {
      if (eventTypeGroup) eventTypeGroup.style.display = 'none';
      if (facilityInterestGroup) facilityInterestGroup.style.display = 'none';
      if (roomCategoryRow) roomCategoryRow.style.display = 'grid';
    } else {
      if (eventTypeGroup) eventTypeGroup.style.display = 'none';
      if (facilityInterestGroup) facilityInterestGroup.style.display = 'none';
      if (roomCategoryRow) roomCategoryRow.style.display = 'none';
    }
  }

  if (inquiryTypeSelect) {
    inquiryTypeSelect.addEventListener('change', adjustFormFields);
    adjustFormFields();
  }

  // 3. Always Automatic Sliding Testimonials Slider
  const track = document.getElementById('testimonialTrack');
  const slides = document.querySelectorAll('.testimonial-slide');
  const dotsContainer = document.getElementById('sliderDots');
  const prevBtn = document.getElementById('sliderPrev');
  const nextBtn = document.getElementById('sliderNext');
  const sliderWrapper = document.getElementById('testimonialSlider');

  if (track && slides.length > 0) {
    let currentIndex = 0;
    const totalSlides = slides.length;
    let autoSlideTimer = null;
    const AUTO_SLIDE_DELAY = 3500; // 3.5 seconds per slide for lively engagement

    // Create indicator dots
    if (dotsContainer) {
      dotsContainer.innerHTML = '';
      slides.forEach((_, idx) => {
        const dot = document.createElement('button');
        dot.className = `slider-dot ${idx === 0 ? 'active' : ''}`;
        dot.setAttribute('aria-label', `Go to review ${idx + 1}`);
        dot.addEventListener('click', () => {
          goToSlide(idx);
          restartAutoSlide();
        });
        dotsContainer.appendChild(dot);
      });
    }

    function updateSlider() {
      track.style.transform = `translateX(-${currentIndex * 100}%)`;
      const dots = document.querySelectorAll('.slider-dot');
      dots.forEach((dot, idx) => {
        dot.classList.toggle('active', idx === currentIndex);
      });
    }

    function goToSlide(index) {
      currentIndex = (index + totalSlides) % totalSlides;
      updateSlider();
    }

    function nextSlide() {
      goToSlide(currentIndex + 1);
    }

    function prevSlide() {
      goToSlide(currentIndex - 1);
    }

    if (nextBtn) {
      nextBtn.addEventListener('click', () => {
        nextSlide();
        restartAutoSlide();
      });
    }

    if (prevBtn) {
      prevBtn.addEventListener('click', () => {
        prevSlide();
        restartAutoSlide();
      });
    }

    // Touch swipe support for mobile devices
    let touchStartX = 0;
    let touchEndX = 0;
    if (sliderWrapper) {
      sliderWrapper.addEventListener('touchstart', (e) => {
        touchStartX = e.changedTouches[0].screenX;
      }, { passive: true });

      sliderWrapper.addEventListener('touchend', (e) => {
        touchEndX = e.changedTouches[0].screenX;
        const diffX = touchStartX - touchEndX;
        if (Math.abs(diffX) > 40) {
          if (diffX > 0) {
            nextSlide();
          } else {
            prevSlide();
          }
          restartAutoSlide();
        }
      }, { passive: true });
    }

    // Unstoppable Continuous Auto-Slide loop
    function startAutoSlide() {
      if (totalSlides > 1) {
        if (autoSlideTimer) clearInterval(autoSlideTimer);
        autoSlideTimer = setInterval(() => {
          nextSlide();
        }, AUTO_SLIDE_DELAY);
      }
    }

    function restartAutoSlide() {
      if (autoSlideTimer) clearInterval(autoSlideTimer);
      startAutoSlide();
    }

    // Keep sliding automatically at all times
    startAutoSlide();

    // Visibility change: resume automatically when user returns to tab
    document.addEventListener('visibilitychange', () => {
      if (!document.hidden) {
        startAutoSlide();
      }
    });
  }

  // 4. Smooth Dynamic Typewriter Animation
  const typewriterElement = document.getElementById('typewriterText');
  if (typewriterElement) {
    const rawWords = typewriterElement.getAttribute('data-words');
    const words = rawWords ? JSON.parse(rawWords) : ["Natural Elegance.", "Tranquil Garden Dining.", "Peaceful Nature Retreats."];
    let wordIndex = 0;
    let charIndex = 0;
    let isDeleting = false;
    let typingSpeed = 100;

    function typeEffect() {
      const currentWord = words[wordIndex];
      
      if (isDeleting) {
        typewriterElement.textContent = currentWord.substring(0, charIndex - 1);
        charIndex--;
        typingSpeed = 50;
      } else {
        typewriterElement.textContent = currentWord.substring(0, charIndex + 1);
        charIndex++;
        typingSpeed = 110;
      }

      if (!isDeleting && charIndex === currentWord.length) {
        typingSpeed = 2200; // Pause at full word
        isDeleting = true;
      } else if (isDeleting && charIndex === 0) {
        isDeleting = false;
        wordIndex = (wordIndex + 1) % words.length;
        typingSpeed = 400; // Pause before typing next word
      }

      setTimeout(typeEffect, typingSpeed);
    }

    typeEffect();
  }

  // 5. Universal Luxury Scroll Reveal & Staggered Choreography Engine
  const autoRevealSelectors = [
    '.section',
    '.section-header',
    '.editorial-text-col',
    '.editorial-visual-col',
    '.card',
    '.team-card',
    '.value-card',
    '.about-stat-card',
    '.gallery-card',
    '.combo-card',
    '.per-kg-card',
    '.highlight-box',
    '.notice-box',
    '.staff-community-banner',
    '.menu-section-block',
    '.form-card',
    '.testimonial-slider-container'
  ];

  // Tag staggered children inside grids
  const staggerContainers = document.querySelectorAll(
    '.grid-2, .grid-3, .grid-4, .team-showcase-grid, .values-grid, .about-stats-grid, .gallery-modern-grid, .combo-grid, .per-kg-grid, .experience-highlights, .responsive-subgrid-2, .hero-quick-stats'
  );
  staggerContainers.forEach(container => {
    Array.from(container.children).forEach((child, idx) => {
      child.style.setProperty('--stagger-delay', `${(idx % 6) * 95}ms`);
      child.classList.add('reveal-stagger-item');
    });
  });

  // Tag directional editorial columns
  document.querySelectorAll('.editorial-showcase-grid').forEach(grid => {
    const isReversed = grid.classList.contains('reversed-grid');
    const textCol = grid.querySelector('.editorial-text-col');
    const visualCol = grid.querySelector('.editorial-visual-col');
    if (textCol) textCol.classList.add(isReversed ? 'reveal-slide-right' : 'reveal-slide-left');
    if (visualCol) visualCol.classList.add(isReversed ? 'reveal-slide-left' : 'reveal-slide-right');
  });

  const allAnimatedElements = document.querySelectorAll(
    [...autoRevealSelectors, '.reveal-on-scroll', '.reveal-stagger-item'].join(', ')
  );

  allAnimatedElements.forEach(el => {
    if (!el.classList.contains('editorial-hero')) {
      el.classList.add('reveal-on-scroll');
    }
  });

  if (allAnimatedElements.length > 0) {
    if ('IntersectionObserver' in window) {
      const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add('revealed');
            observer.unobserve(entry.target);
          }
        });
      }, {
        threshold: 0.06,
        rootMargin: '0px 0px -35px 0px'
      });

      document.querySelectorAll('.reveal-on-scroll').forEach(el => revealObserver.observe(el));
    } else {
      document.querySelectorAll('.reveal-on-scroll').forEach(el => el.classList.add('revealed'));
    }
  }

  // 6. Global Dining Table Reservation System
  window.KharkaTableBooking = {
    modalId: 'tableBookingModal',

    open() {
      const modal = document.getElementById(this.modalId);
      if (modal) {
        modal.classList.add('open');
        document.body.style.overflow = 'hidden';

        // Pre-fill today's date if empty
        const dateInput = document.getElementById('resDate');
        if (dateInput && !dateInput.value) {
          const today = new Date().toISOString().split('T')[0];
          dateInput.value = today;
          dateInput.min = today;
        }

        // Focus first input
        setTimeout(() => {
          const nameInput = document.getElementById('resGuestName');
          if (nameInput) nameInput.focus();
        }, 150);
      }
    },

    close() {
      const modal = document.getElementById(this.modalId);
      if (modal) {
        modal.classList.remove('open');
        document.body.style.overflow = '';
      }
    }
  };

  // Bind Navbar "Book Table" button
  const navBookTableBtn = document.getElementById('navBookTableBtn');
  if (navBookTableBtn) {
    navBookTableBtn.addEventListener('click', () => {
      window.KharkaTableBooking.open();
    });
  }

  // Bind modal close buttons and backdrop clicks
  const tableModal = document.getElementById('tableBookingModal');
  const tableModalClose = document.getElementById('tableModalClose');

  if (tableModalClose) {
    tableModalClose.addEventListener('click', () => {
      window.KharkaTableBooking.close();
    });
  }

  if (tableModal) {
    tableModal.addEventListener('click', (e) => {
      if (e.target === tableModal) {
        window.KharkaTableBooking.close();
      }
    });

    // Close on Escape key
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && tableModal.classList.contains('open')) {
        window.KharkaTableBooking.close();
      }
    });
  }

  // Handle Table Reservation Form Submission (Direct to WhatsApp)
  const tableForm = document.getElementById('tableReservationForm');
  const resortWhatsApp = window.RESORT_WHATSAPP || "97798587508701";

  if (tableForm) {
    tableForm.addEventListener('submit', (e) => {
      e.preventDefault();

      const guestName = document.getElementById('resGuestName')?.value.trim();
      const phone = document.getElementById('resPhone')?.value.trim();
      const date = document.getElementById('resDate')?.value;
      const time = document.getElementById('resTime')?.value;
      const guests = document.getElementById('resGuests')?.value;
      const zone = document.getElementById('resDiningZone')?.value;
      const notes = document.getElementById('resNotes')?.value.trim();

      if (!guestName || !phone || !date) {
        alert('Please fill in your name, contact phone, and preferred date.');
        return;
      }

      const messageText = 
`🪑 *TABLE RESERVATION REQUEST — THE KHARKA RESORT*
---------------------------------------
👤 *Guest Name:* ${guestName}
📞 *Contact / WhatsApp:* ${phone}
📅 *Reservation Date:* ${date}
⏰ *Time Slot:* ${time}
👥 *Party Size:* ${guests}
🌿 *Preferred Ambience:* ${zone}
${notes ? `✨ *Special Request / Occasion:* ${notes}\n` : ''}---------------------------------------
_Sent via Kharka Resort Online Table Booking System_
Please confirm table availability and booking status. Thank you! 🙏`;

      const encodedMsg = encodeURIComponent(messageText);
      const whatsappUrl = `https://wa.me/${resortWhatsApp}?text=${encodedMsg}`;

      window.open(whatsappUrl, '_blank');
      window.KharkaTableBooking.close();
    });
  }
});

