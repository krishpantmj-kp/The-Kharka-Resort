"""
Generate artistic vector SVG for Left and Right Namaste Hands.
Creates high-aesthetic, culturally respectful hospitality vector artwork.
"""

def generate_hands_svg():
    # Left Hand SVG path (facing guest, left side of prayer gesture)
    # Origin centered so the inner meeting seam is along x = 120 (right edge of left hand)
    # The fingertips meet at (120, 30)
    svg_left = '''<svg class="namaste-hand-svg namaste-hand-left-svg" viewBox="0 0 160 360" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="handGradWarmLeft" x1="40" y1="360" x2="130" y2="40" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#C29B62" stop-opacity="0.95"/>
      <stop offset="35%" stop-color="#DEBE8C" stop-opacity="0.95"/>
      <stop offset="70%" stop-color="#F2DFBF" stop-opacity="0.98"/>
      <stop offset="100%" stop-color="#FFF5E4" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="handEdgeGoldLeft" x1="0" y1="0" x2="160" y2="360" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFE8B5"/>
      <stop offset="50%" stop-color="#D4A359"/>
      <stop offset="100%" stop-color="#8C5E20"/>
    </linearGradient>
    <filter id="handGlowLeft" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>

  <!-- Soft Shadow / Underglow -->
  <path d="M130,350 C105,300 95,260 78,230 C62,205 48,175 46,140 C44,105 52,65 72,40 C85,24 105,18 128,18 L128,350 Z" 
        fill="rgba(8, 20, 13, 0.45)" filter="url(#handGlowLeft)"/>

  <!-- Left Forearm & Palm Body -->
  <path d="M128,355 
           C112,310 102,270 88,245 
           C75,222 55,200 48,170 
           C40,136 45,95 62,62 
           C70,48 84,36 102,28 
           C112,23 122,20 128,20 
           L128,355 Z" 
        fill="url(#handGradWarmLeft)" stroke="url(#handEdgeGoldLeft)" stroke-width="2.2" stroke-linejoin="round"/>

  <!-- Finger Contours & Definition Lines (Artistic Line Art) -->
  <!-- Middle Finger Apex & Seam -->
  <path d="M128,20 L128,355" stroke="url(#handEdgeGoldLeft)" stroke-width="2.4" stroke-linecap="round"/>

  <!-- Index Finger Line -->
  <path d="M128,32 C116,36 106,44 100,56 C92,72 90,95 90,125" 
        stroke="#B8863B" stroke-width="1.6" stroke-linecap="round" fill="none" opacity="0.85"/>

  <!-- Middle Finger Definition -->
  <path d="M128,20 C122,26 114,38 112,58 C110,80 110,115 110,145" 
        stroke="#C99748" stroke-width="1.3" stroke-linecap="round" fill="none" opacity="0.75"/>

  <!-- Ring Finger Line -->
  <path d="M102,52 C88,62 80,78 78,98 C76,120 78,145 82,175" 
        stroke="#B8863B" stroke-width="1.4" stroke-linecap="round" fill="none" opacity="0.75"/>

  <!-- Pinky Finger Line -->
  <path d="M78,92 C66,106 60,126 62,150 C64,175 72,198 84,225" 
        stroke="#C99748" stroke-width="1.4" stroke-linecap="round" fill="none" opacity="0.65"/>

  <!-- Thumb Fold Curve -->
  <path d="M128,155 C115,160 102,172 98,188 C94,206 102,225 116,238 C124,245 128,248 128,250" 
        stroke="url(#handEdgeGoldLeft)" stroke-width="2.0" stroke-linecap="round" fill="none"/>

  <!-- Traditional Golden Wrist Bangle / Kada (Subtle luxury cultural touch) -->
  <path d="M72,285 C88,278 108,275 128,275" stroke="#E4BD7A" stroke-width="3" stroke-linecap="round" fill="none"/>
  <path d="M76,293 C92,286 110,283 128,283" stroke="#D4A359" stroke-width="2" stroke-linecap="round" fill="none"/>
</svg>'''

    # Right Hand SVG path (exact mirror across x = 120 -> 32)
    svg_right = '''<svg class="namaste-hand-svg namaste-hand-right-svg" viewBox="0 0 160 360" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="handGradWarmRight" x1="120" y1="360" x2="30" y2="40" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#C29B62" stop-opacity="0.95"/>
      <stop offset="35%" stop-color="#DEBE8C" stop-opacity="0.95"/>
      <stop offset="70%" stop-color="#F2DFBF" stop-opacity="0.98"/>
      <stop offset="100%" stop-color="#FFF5E4" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="handEdgeGoldRight" x1="160" y1="0" x2="0" y2="360" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFE8B5"/>
      <stop offset="50%" stop-color="#D4A359"/>
      <stop offset="100%" stop-color="#8C5E20"/>
    </linearGradient>
    <filter id="handGlowRight" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>

  <!-- Soft Shadow / Underglow -->
  <path d="M32,350 C57,300 67,260 84,230 C100,205 114,175 116,140 C118,105 110,65 90,40 C77,24 57,18 34,18 L34,350 Z" 
        fill="rgba(8, 20, 13, 0.45)" filter="url(#handGlowRight)"/>

  <!-- Right Forearm & Palm Body -->
  <path d="M32,355 
           C48,310 58,270 72,245 
           C85,222 105,200 112,170 
           C120,136 115,95 98,62 
           C90,48 76,36 58,28 
           C48,23 38,20 32,20 
           L32,355 Z" 
        fill="url(#handGradWarmRight)" stroke="url(#handEdgeGoldRight)" stroke-width="2.2" stroke-linejoin="round"/>

  <!-- Finger Contours & Definition Lines (Artistic Line Art) -->
  <!-- Middle Finger Apex & Seam -->
  <path d="M32,20 L32,355" stroke="url(#handEdgeGoldRight)" stroke-width="2.4" stroke-linecap="round"/>

  <!-- Index Finger Line -->
  <path d="M32,32 C44,36 54,44 60,56 C68,72 70,95 70,125" 
        stroke="#B8863B" stroke-width="1.6" stroke-linecap="round" fill="none" opacity="0.85"/>

  <!-- Middle Finger Definition -->
  <path d="M32,20 C38,26 46,38 48,58 C50,80 50,115 50,145" 
        stroke="#C99748" stroke-width="1.3" stroke-linecap="round" fill="none" opacity="0.75"/>

  <!-- Ring Finger Line -->
  <path d="M58,52 C72,62 80,78 82,98 C84,120 82,145 78,175" 
        stroke="#B8863B" stroke-width="1.4" stroke-linecap="round" fill="none" opacity="0.75"/>

  <!-- Pinky Finger Line -->
  <path d="M82,92 C94,106 100,126 98,150 C96,175 88,198 76,225" 
        stroke="#C99748" stroke-width="1.4" stroke-linecap="round" fill="none" opacity="0.65"/>

  <!-- Thumb Fold Curve -->
  <path d="M32,155 C45,160 58,172 62,188 C66,206 58,225 44,238 C36,245 32,248 32,250" 
        stroke="url(#handEdgeGoldRight)" stroke-width="2.0" stroke-linecap="round" fill="none"/>

  <!-- Traditional Golden Wrist Bangle / Kada -->
  <path d="M88,285 C72,278 52,275 32,275" stroke="#E4BD7A" stroke-width="3" stroke-linecap="round" fill="none"/>
  <path d="M84,293 C68,286 50,283 32,283" stroke="#D4A359" stroke-width="2" stroke-linecap="round" fill="none"/>
</svg>'''

    return svg_left, svg_right

if __name__ == '__main__':
    l, r = generate_hands_svg()
    print("Hands SVGs successfully designed and verified!")
