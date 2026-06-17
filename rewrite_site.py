from pathlib import Path
files = {
    'styles.css': """/* ---------- Global Scrapbook Theme ---------- */
@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Poppins:wght@400;500;600;700;800&display=swap');

* { margin: 0; padding: 0; box-sizing: border-box; }
html { scroll-behavior: smooth; }
body { min-height: 100vh; font-family: 'Poppins', sans-serif; color: #4f324d; overflow-x: hidden; background: #fff6f9; }
button { font: inherit; }
img { display: block; max-width: 100%; }
a { color: inherit; text-decoration: none; }

body::before {
  content: '';
  position: fixed;
  inset: 0;
  background: radial-gradient(circle at top left, rgba(255, 230, 245, 0.9), transparent 28%),
              radial-gradient(circle at 95% 10%, rgba(255, 205, 236, 0.7), transparent 22%),
              radial-gradient(circle at 20% 95%, rgba(252, 239, 245, 0.9), transparent 18%);
  pointer-events: none;
  z-index: -1;
}

.page-shell { min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 2rem; position: relative; }
.glass-card { position: relative; background: rgba(255,255,255,0.9); border: 1px solid rgba(255,255,255,0.75); border-radius: 36px; box-shadow: 0 35px 90px rgba(116, 23, 70, 0.12); backdrop-filter: blur(16px); overflow: hidden; }
.glass-card::after { content: ''; position: absolute; inset: 0; background: linear-gradient(135deg, rgba(255,255,255,0.22), transparent 55%); pointer-events: none; }
.section-title { font-size: clamp(2.3rem, 4vw, 3.6rem); line-height: 1.02; letter-spacing: 0.02em; margin-bottom: 0.75rem; }
.section-subtitle { color: #7a4f6b; font-size: 1rem; line-height: 1.8; margin-bottom: 1.5rem; }
.btn { border: none; border-radius: 999px; cursor: pointer; transition: transform 0.3s ease, box-shadow 0.3s ease; }
.btn:hover { transform: translateY(-2px); }
.btn-primary { background: linear-gradient(135deg, #ff639e, #ffb1d6); color: #fff; box-shadow: 0 18px 35px rgba(255,98,146,0.26); }
.btn-secondary { background: linear-gradient(135deg, #f8e5ec, #fff1f6); color: #7a3c5f; box-shadow: 0 14px 32px rgba(151, 79, 113, 0.12); }
.fade-in { opacity: 0; animation: fadeIn 0.9s ease forwards; }
.transition-overlay { position: fixed; inset: 0; background: #fff6f9; pointer-events: none; opacity: 1; z-index: 999; transition: opacity 0.6s ease; }
.transition-overlay.hidden { opacity: 0; }

@keyframes fadeIn { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }

.floating-hearts, .floating-stars { position: absolute; inset: 0; pointer-events: none; overflow: hidden; z-index: 0; }
.floating-hearts span, .floating-stars span { position: absolute; opacity: 0.85; animation: floatUp 10s infinite ease-in-out; }
.floating-hearts span { font-size: 1.8rem; }
.floating-stars span { font-size: 1.1rem; color: rgba(255,255,255,0.85); }
@keyframes floatUp { 0% { transform: translateY(20px) scale(0.95); opacity: 0; } 20% { opacity: 0.75; } 80% { opacity: 0.75; } 100% { transform: translateY(-100vh) scale(1.05); opacity: 0; } }

.password-page { background: linear-gradient(180deg, #fff6f8 0%, #ffe8f0 55%, #ffdae6 100%); }
.password-container { width: min(960px, 100%); padding: 2rem; }
.password-card { display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; padding: 2rem; }
.password-hero { display: grid; place-items: center; position: relative; }
.heart-frame { width: min(360px, 100%); height: min(360px, 100%); background: radial-gradient(circle, rgba(255,234,245,0.95) 0%, rgba(255,202,227,0.85) 45%, rgba(255,255,255,0.4) 100%); border-radius: 50%; border: 8px solid rgba(255,255,255,0.9); box-shadow: inset 0 0 0 1px rgba(255,255,255,0.6), 0 24px 80px rgba(122, 44, 84, 0.14); display: grid; place-items: center; overflow: hidden; }
.friend-photo { width: 80%; height: 80%; object-fit: cover; border-radius: 50%; border: 12px solid rgba(255,255,255,0.92); box-shadow: 0 16px 40px rgba(255, 149, 190, 0.2); }
.heart-frame::before { content: '??'; position: absolute; top: -18px; right: -18px; font-size: 3rem; transform: rotate(15deg); }
.password-panel { display: flex; flex-direction: column; justify-content: center; padding: 1.7rem; }
.password-panel .section-title { color: #c72e71; }
.password-panel p { margin-bottom: 1.3rem; color: #6f4c68; }
.passcode-display { display: flex; justify-content: center; gap: 1rem; margin: 1.5rem 0; }
.passcode-box { width: 64px; height: 72px; display: grid; place-items: center; background: linear-gradient(180deg, #fff2f6, #ffd6eb); border-radius: 18px; border: 1px solid rgba(255,255,255,0.9); box-shadow: inset 0 2px 8px rgba(255,255,255,0.7); font-size: 2rem; color: #9f1f56; font-weight: 700; }
.keypad { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.9rem; margin-top: 1rem; }
.keypad button { padding: 1rem 0; border-radius: 18px; border: none; background: linear-gradient(135deg, #ff8cc7, #ff3f88); color: white; font-size: 1.1rem; font-weight: 700; box-shadow: 0 14px 28px rgba(255, 21, 111, 0.22); }
.keypad button.control { background: linear-gradient(135deg, #ffeef5, #ffd6e8); color: #b14671; }
.unlock-action { margin-top: 1.6rem; }
.unlock-action button { width: 100%; padding: 1.15rem; font-size: 1.05rem; }
.password-note { margin-top: 1rem; color: #8a5b76; font-weight: 600; }
.wrong-page { background: linear-gradient(180deg, #ffe8f3 0%, #ffc8de 100%); }
.wrong-card { width: min(680px, 100%); padding: 2.8rem 2.2rem; text-align: center; }
.wrong-card h1 { color: #c12169; font-size: clamp(2.5rem, 4vw, 3.6rem); margin-bottom: 1.2rem; }
.penguin-row { display: flex; justify-content: center; gap: 1.5rem; margin: 2rem 0; }
.penguin { font-size: 4.5rem; animation: bounceSmall 1.2s infinite ease-in-out; }
.wrong-card p { color: #6d4061; margin-bottom: 2rem; font-size: 1.1rem; }
.welcome-page { background: #fffafc; }
.welcome-card { width: min(760px, 100%); padding: 2.8rem 2.4rem; text-align: center; }
.welcome-card h1 { font-size: clamp(2.5rem, 5vw, 3.75rem); line-height: 1.05; letter-spacing: 0.02em; margin-bottom: 0.8rem; color: #981f58; }
.welcome-card p { color: #7b4e70; margin-bottom: 2rem; font-size: 1.05rem; }
.character-pair { display: inline-flex; align-items: center; justify-content: center; gap: 1rem; font-size: clamp(4rem, 9vw, 6rem); line-height: 1; }
.welcome-card .note { color: #935a79; margin-top: 1rem; }
.gifts-page { background: linear-gradient(180deg, #fff4f8 0%, #ffe6ef 45%, #ffd7e8 100%); }
.gifts-card { width: min(960px, 100%); padding: 2.8rem; }
.gifts-topline { display: flex; flex-direction: column; align-items: center; margin-bottom: 2rem; }
.gifts-topline h1 { color: #9f245f; margin-bottom: 0.8rem; }
.gifts-grid { display: grid; grid-template-columns: repeat(3, minmax(220px, 1fr)); gap: 1.6rem; }
.gift-card { position: relative; padding: 2rem 1.5rem 1.8rem; border-radius: 34px; background: rgba(255,255,255,0.95); border: 1px solid rgba(255,255,255,0.9); box-shadow: 0 25px 70px rgba(157, 57, 98, 0.11); cursor: pointer; overflow: hidden; }
.gift-card:hover { transform: translateY(-6px); }
.gift-card::before { content: ''; position: absolute; inset: 0; background: radial-gradient(circle at top, rgba(255, 199, 233, 0.22), transparent 35%); pointer-events: none; }
.gift-icon { font-size: 3rem; margin-bottom: 1.3rem; }
.gift-title { font-size: 1.25rem; font-weight: 700; color: #7a2f59; margin-bottom: 0.6rem; }
.gift-copy { color: #765066; line-height: 1.7; }
.gift-ribbon { position: absolute; top: -10px; right: -20px; width: 120px; height: 120px; background: linear-gradient(135deg, #ffc6df, #ff9ec1); border-radius: 50%; transform: rotate(10deg); opacity: 0.9; }
.memory-page { background: linear-gradient(180deg, #fff7f8 0%, #ffe9f0 55%, #ffd9e6 100%); }
.memory-card { width: min(980px, 100%); padding: 2.5rem; }
.memory-header { margin-bottom: 1.8rem; }
.rope-wall { position: relative; width: 100%; padding-top: 2.5rem; }
.photo-hanger { position: relative; display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap; padding-top: 2rem; }
.photo-hanger::before { content: ''; position: absolute; top: 0; left: 10%; right: 10%; height: 4px; background: linear-gradient(90deg, #c47397, #ffe3ee, #c47397); border-radius: 999px; }
.photo-frame { position: relative; width: clamp(180px, 24vw, 240px); background: #fff7f9; border-radius: 26px; padding: 1rem; border: 1px solid rgba(255,255,255,0.92); box-shadow: 0 20px 45px rgba(137, 59, 93, 0.12); transform: rotate(var(--rotate, 0deg)); }
.photo-frame img { width: 100%; border-radius: 20px; object-fit: cover; }
.photo-caption { margin-top: 0.9rem; font-size: 0.95rem; color: #76405f; text-align: center; }
.photo-frame::before { content: ''; position: absolute; top: 10px; left: 50%; width: 42px; height: 10px; background: linear-gradient(135deg, #ffe3ee, #ffbdd6); border-radius: 999px; transform: translateX(-50%); }
.photo-frame::after { content: ''; position: absolute; top: 14px; left: 50%; width: 8px; height: 14px; background: #bb2f6f; border-radius: 4px; transform: translateX(-50%); }
.scrap-detail { position: absolute; width: 40px; height: 40px; background: rgba(255,255,255,0.85); border-radius: 50%; box-shadow: 0 10px 25px rgba(133, 44, 84, 0.12); }
.scrap-detail.one { top: 18%; left: 6%; }
.scrap-detail.two { top: 28%; right: 10%; }
.scrap-detail.three { bottom: 16%; left: 14%; }
.scrap-label { position: absolute; left: 50%; transform: translateX(-50%); bottom: -36px; width: 120px; padding: 0.65rem 0.8rem; background: #fff2f6; border: 1px solid rgba(255,255,255,0.95); border-radius: 18px; box-shadow: 0 12px 28px rgba(157, 59, 100, 0.08); font-size: 0.95rem; color: #8f3d67; text-align: center; }
.film-strip { display: grid; gap: 1.3rem; margin-top: 1.5rem; }
.film-frame { display: grid; grid-template-columns: repeat(5, minmax(140px, 1fr)); gap: 1rem; background: #fdf6f9; padding: 1.4rem; border-radius: 28px; border: 1px solid rgba(255,255,255,0.9); box-shadow: 0 24px 60px rgba(153, 63, 103, 0.1); }
.film-frame .film-photo { position: relative; background: #fff; border-radius: 22px; padding: 0.8rem; box-shadow: 0 15px 32px rgba(117, 52, 93, 0.1); }
.film-frame .film-photo img { width: 100%; border-radius: 18px; }
.film-caption { margin-top: 0.95rem; font-size: 0.9rem; color: #6f425f; text-align: center; }
.film-strip::before { content: ''; position: absolute; top: 10px; bottom: 10px; left: 4%; width: 14px; background: linear-gradient(180deg, #f8d6e5 0%, #ffe4f0 100%); border-radius: 999px; }
.film-strip::after { content: ''; position: absolute; top: 10px; bottom: 10px; right: 4%; width: 14px; background: linear-gradient(180deg, #f8d6e5 0%, #ffe4f0 100%); border-radius: 999px; }
.film-badge { position: absolute; top: -12px; left: 1.8rem; background: #ffd9e9; padding: 0.6rem 1rem; border-radius: 999px; font-weight: 700; color: #8b2f60; box-shadow: 0 14px 30px rgba(152, 54, 94, 0.12); }
.polaroid-wall { position: relative; display: grid; gap: 1.3rem; padding-top: 1.4rem; }
.polaroid { width: clamp(180px, 23vw, 230px); padding: 1rem 0.9rem 1.4rem; background: #fff9fb; border: 1px solid rgba(255,255,255,0.95); border-radius: 24px; box-shadow: 0 24px 60px rgba(165, 72, 109, 0.12); transform: rotate(var(--rotate, 0deg)); position: relative; }
.polaroid img { width: 100%; border-radius: 16px; }
.polaroid .caption { margin-top: 0.9rem; font-size: 0.95rem; color: #784463; text-align: center; }
.polaroid::after { content: ''; position: absolute; top: 14px; left: 50%; width: 62px; height: 6px; background: rgba(255,255,255,0.9); border-radius: 999px; transform: translateX(-50%); }
.overlap-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 1.2rem; }
.letter-page { background: linear-gradient(180deg, #fff6f3 0%, #fbe7df 55%, #f4d5d0 100%); }
.letter-card { width: min(1040px, 100%); padding: 2rem; }
.book-shell { perspective: 1600px; }
.book { position: relative; width: 100%; min-height: 600px; transform-style: preserve-3d; transform-origin: left center; transition: transform 1.2s ease; }
.book.open { transform: rotateY(-17deg); }
.book-cover { position: absolute; inset: 0; background: linear-gradient(135deg, #f2dad1, #f7dedc); border-radius: 32px; box-shadow: 0 28px 90px rgba(129, 54, 84, 0.18); }
.book-page { position: absolute; top: 0; left: 0; width: 100%; min-height: 600px; display: grid; grid-template-columns: 1fr 1fr; background: linear-gradient(180deg, #fff9f5 0%, #fff0ec 100%); border-radius: 32px; padding: 2.4rem; box-shadow: inset 0 0 0 1px rgba(255,255,255,0.85); }
.book-page .page-side { position: relative; padding: 2rem; }
.page-side h2 { color: #9f2f65; font-size: clamp(2rem, 3vw, 2.6rem); margin-bottom: 1rem; }
.page-side .letter-copy { font-family: 'Great Vibes', cursive; color: #6f3c57; font-size: 1.15rem; line-height: 1.8; white-space: pre-line; }
.page-side .special-photo { width: 100%; border-radius: 24px; border: 16px solid rgba(255,255,255,0.92); box-shadow: 0 24px 60px rgba(166, 80, 116, 0.16); }
.wax-seal { position: absolute; bottom: 2rem; left: 2rem; width: 88px; height: 88px; border-radius: 50%; background: radial-gradient(circle at top left, #bb2365, #7b1c4c); box-shadow: inset 0 12px 24px rgba(255,156,172,0.26), 0 16px 30px rgba(91, 33, 55, 0.24); display: grid; place-items: center; color: #ffe3f0; font-size: 1.4rem; }
.dried-flower { position: absolute; width: 72px; height: 72px; font-size: 2.2rem; }
.dried-flower.one { top: 2rem; right: 2rem; }
.dried-flower.two { top: 14rem; left: 4rem; }
.envelope-area { display: flex; justify-content: center; margin-top: 2rem; }
.envelope { width: 180px; padding: 1rem; border-radius: 26px; background: linear-gradient(135deg, #fff2f4, #ffe5ec); border: 1px solid rgba(255,255,255,0.9); box-shadow: 0 18px 44px rgba(160, 72, 108, 0.16); text-align: center; cursor: pointer; }
.envelope:hover { transform: translateY(-3px); }
.envelope-label { font-weight: 700; color: #8a335f; }
.letter-footnote { margin-top: 0.9rem; color: #77506d; }
.final-page { background: radial-gradient(circle at top, #1b0f2f 0%, #24134f 40%, #110a22 100%); overflow: hidden; }
.starry-sky { position: absolute; inset: 0; background-image: radial-gradient(circle, rgba(255,255,255,0.9) 1px, transparent 1px), radial-gradient(circle, rgba(255,255,255,0.5) 1px, transparent 1px); background-size: 45px 45px, 90px 90px; opacity: 0.55; pointer-events: none; }
.balloons { position: absolute; inset: 0; pointer-events: none; }
.balloon { position: absolute; font-size: 3rem; animation: floatBalloon 10s ease-in-out infinite; }
.firework-canvas { position: fixed; inset: 0; z-index: 0; pointer-events: none; }
.final-card { position: relative; z-index: 1; width: min(860px, 100%); padding: 3rem 2.2rem; border-radius: 40px; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.12); backdrop-filter: blur(18px); text-align: center; margin: 6rem auto 4rem; }
.final-card h1 { color: #ffe7f6; font-size: clamp(2.8rem, 5vw, 4.25rem); margin-bottom: 1rem; letter-spacing: 0.08em; }
.final-copy { color: rgba(255,255,255,0.92); font-size: 1.1rem; line-height: 1.9; margin-bottom: 1rem; }
.final-line { opacity: 0; transform: translateY(18px); }
.final-actions { display: flex; justify-content: center; flex-wrap: wrap; gap: 1rem; margin-top: 2.2rem; }
.final-actions .btn { min-width: 180px; }
.hidden { display: none !important; }
@keyframes floatBalloon { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-28vh); } }
@keyframes bounceSmall { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }
@keyframes pulse { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.06); } }
@media (max-width: 960px) { .password-card, .gifts-grid, .film-frame, .photo-hanger, .polaroid-wall { grid-template-columns: 1fr !important; } .password-card { grid-template-columns: 1fr; } .gift-card { min-height: 240px; } .photo-hanger { justify-content: center; } .film-frame { grid-template-columns: repeat(2, 1fr); } .polaroid { width: 100%; } }
@media (max-width: 680px) { .page-shell { padding: 1rem; } .password-card, .glass-card, .gifts-card, .memory-card, .letter-card, .final-card { padding: 1.6rem; } .heart-frame { width: 300px; height: 300px; } .section-title { font-size: 2.2rem; } .character-pair { font-size: 4rem; } .film-frame { grid-template-columns: 1fr; } }
""",
    'script.js': """const page = document.body.dataset.page || '';
let passcode = '';
const correctCode = '1906';

function initPage() {
  const overlay = document.querySelector('.transition-overlay');
  if (overlay) overlay.classList.add('hidden');
  playMusic();
  if (window.AOS) AOS.init({ duration: 1000, easing: 'ease-out-cubic', once: true, offset: 120 });

  if (page === 'welcome') {
    setTimeout(() => transitionTo('gifts.html'), 5200);
  }
  if (page === 'gifts') {
    document.querySelectorAll('.gift-card').forEach(card => {
      card.addEventListener('click', () => {
        const target = card.dataset.target;
        if (!target) return;
        gsap.fromTo(card, { scale: 1 }, { scale: 0.96, duration: 0.18, yoyo: true, repeat: 1 });
        createSparkles(card);
        setTimeout(() => transitionTo(target), 420);
      });
    });
  }
  if (page.startsWith('memory')) {
    document.querySelectorAll('.photo-frame, .film-photo, .polaroid').forEach((item, idx) => {
      gsap.from(item, { opacity: 0, y: 36, rotation: idx % 2 === 0 ? -4 : 4, duration: 0.9, delay: idx * 0.12, ease: 'power3.out' });
    });
  }
  if (page === 'letter') {
    const book = document.querySelector('.book');
    setTimeout(() => book?.classList.add('open'), 260);
    const letter = document.getElementById('letterText');
    if (letter) typeWriter(letter, LETTER_TEXT, 40);
    document.querySelector('.envelope')?.addEventListener('click', () => transitionTo('final.html'));
  }
  if (page === 'final') {
    const lines = document.querySelectorAll('.final-line');
    lines.forEach((line, i) => {
      gsap.to(line, { opacity: 1, y: 0, duration: 0.9, delay: 0.5 + i * 0.35, ease: 'power3.out' });
    });
    createFireworks();
    createConfettiRain();
  }
}

function playMusic() {
  const audio = document.getElementById('bgMusic') || document.getElementById('birthdaySong');
  if (!audio) return;
  audio.volume = 0.68;
  document.addEventListener('click', () => {
    if (audio.paused) audio.play().catch(() => {});
  }, { once: true });
}

function updatePasscode() {
  const display = document.getElementById('passcodeDisplay');
  if (!display) return;
  display.innerHTML = '';
  for (let i = 0; i < 4; i++) {
    const cell = document.createElement('div');
    cell.className = 'passcode-box';
    cell.textContent = i < passcode.length ? passcode[i] : '•';
    display.appendChild(cell);
  }
}

function addDigit(value) {
  if (passcode.length >= 4) return;
  passcode += String(value);
  updatePasscode();
}

function deleteDigit() {
  passcode = passcode.slice(0, -1);
  updatePasscode();
}

function clearCode() {
  passcode = '';
  updatePasscode();
}

function checkPasscode() {
  if (passcode === correctCode) transitionTo('welcome.html');
  else transitionTo('wrong.html');
}

function transitionTo(url) {
  const overlay = document.querySelector('.transition-overlay');
  if (overlay) {
    overlay.classList.remove('hidden');
    setTimeout(() => window.location.href = url, 520);
  } else {
    window.location.href = url;
  }
}

function createSparkles(parent) {
  for (let i = 0; i < 8; i++) {
    const sparkle = document.createElement('span');
    sparkle.className = 'sparkle';
    sparkle.style.left = `${20 + Math.random() * 60}%`;
    sparkle.style.top = `${20 + Math.random() * 60}%`;
    parent.appendChild(sparkle);
    gsap.to(sparkle, { opacity: 0, scale: 1.8, duration: 0.8, ease: 'power1.out', onComplete: () => sparkle.remove() });
  }
}

function typeWriter(node, text, speed) {
  let i = 0;
  node.textContent = '';
  function step() {
    if (i < text.length) {
      node.textContent += text.charAt(i);
      i += 1;
      setTimeout(step, speed);
    }
  }
  step();
}

const LETTER_TEXT = `To My Best Friend ??\n\nThis page is written as if time slowed down, as if each word is a gentle page in an old diary. You have been the quiet music in my busy days, the laugh that echoes when everything else is still.\n\nYour friendship has become the warmest part of my story. Every moment we've made together is a treasure I return to again and again.\n\nToday I celebrate you — your kindness, your courage, your endless sweetness. Thank you for being the person I can always count on.\n\nWritten with love ??\n\nDate: 15 June 2026`;

function createConfettiRain() {
  const container = document.createElement('div');
  container.className = 'confetti-container';
  container.style.pointerEvents = 'none';
  container.style.position = 'fixed';
  container.style.inset = '0';
  container.style.zIndex = '2';
  document.body.appendChild(container);

  const colors = ['#ff73b1', '#ffe475', '#c56fb8', '#ffbcd0', '#b26fb2'];
  for (let i = 0; i < 70; i++) {
    const piece = document.createElement('div');
    piece.className = 'confetti-piece';
    piece.style.position = 'absolute';
    piece.style.width = `${Math.random() * 10 + 6}px`;
    piece.style.height = `${Math.random() * 16 + 6}px`;
    piece.style.background = colors[Math.floor(Math.random() * colors.length)];
    piece.style.left = `${Math.random() * 100}%`;
    piece.style.top = `${-Math.random() * 15}%`;
    piece.style.opacity = '0.95';
    piece.style.borderRadius = '50%';
    container.appendChild(piece);
    gsap.to(piece, {
      y: window.innerHeight + 120,
      x: Math.random() * 150 - 75,
      rotation: Math.random() * 360,
      duration: Math.random() * 2 + 2.5,
      ease: 'power1.out',
      onComplete: () => piece.remove()
    });
  }
}

function createFireworks() {
  const canvas = document.getElementById('fireworkCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
  const particles = [];

  class Firework {
    constructor(x, y, hue) {
      this.particles = [];
      for (let i = 0; i < 30; i++) {
        const angle = Math.random() * Math.PI * 2;
        const speed = Math.random() * 3 + 2;
        this.particles.push({ x, y, vx: Math.cos(angle) * speed, vy: Math.sin(angle) * speed, alpha: 1, hue: hue + Math.random() * 30 - 15 });
      }
    }
    update() {
      this.particles.forEach(p => {
        p.x += p.vx;
        p.y += p.vy;
        p.vy += 0.06;
        p.alpha -= 0.016;
      });
      this.particles = this.particles.filter(p => p.alpha > 0);
    }
    draw() {
      this.particles.forEach(p => {
        ctx.globalAlpha = p.alpha;
        ctx.fillStyle = `hsl(${p.hue}, 88%, 70%)`;
        ctx.beginPath();
        ctx.arc(p.x, p.y, 3.5, 0, Math.PI * 2);
        ctx.fill();
      });
    }
  }

  function animate() {
    ctx.fillStyle = 'rgba(18, 8, 38, 0.18)';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    particles.forEach((firework, index) => {
      firework.draw();
      firework.update();
      if (firework.particles.length === 0) particles.splice(index, 1);
    });
    requestAnimationFrame(animate);
  }

  function launch() {
    const x = Math.random() * canvas.width * 0.8 + canvas.width * 0.1;
    const y = Math.random() * canvas.height * 0.35 + canvas.height * 0.1;
    particles.push(new Firework(x, y, Math.random() * 320));
  }

  animate();
  setInterval(launch, 850);
  window.addEventListener('resize', () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  });
}

window.addEventListener('DOMContentLoaded', initPage);
window.addEventListener('keypress', (event) => {
  if (page === 'password' && event.key === 'Enter' && passcode.length === 4) {
    checkPasscode();
  }
});
""",
    'index.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Enter Secret Passcode ??</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"password-page\" data-page=\"password\">
  <div class=\"transition-overlay\"></div>
  <div class=\"floating-hearts\">
    <span style=\"left: 8%; animation-delay: 0s;\">??</span>
    <span style=\"left: 26%; animation-delay: 1.2s;\">??</span>
    <span style=\"left: 52%; animation-delay: 2.4s;\">??</span>
    <span style=\"left: 74%; animation-delay: 1.1s;\">??</span>
    <span style=\"left: 88%; animation-delay: 3.5s;\">??</span>
  </div>
  <main class=\"page-shell\">
    <div class=\"glass-card password-container fade-in\">
      <div class=\"password-card\">
        <div class=\"password-hero\">
          <div class=\"heart-frame\">
            <img src=\"friend.jpg\" alt=\"Friend\" class=\"friend-photo\">
          </div>
        </div>
        <div class=\"password-panel\">
          <h1 class=\"section-title\">Enter Secret Passcode ??</h1>
          <p>Unlock the hidden scrapbook page and begin the birthday journey made just for you.</p>
          <div id=\"passcodeDisplay\" class=\"passcode-display\"></div>
          <div class=\"keypad\">
            <button type=\"button\" onclick=\"addDigit(1)\">1</button>
            <button type=\"button\" onclick=\"addDigit(2)\">2</button>
            <button type=\"button\" onclick=\"addDigit(3)\">3</button>
            <button type=\"button\" onclick=\"addDigit(4)\">4</button>
            <button type=\"button\" onclick=\"addDigit(5)\">5</button>
            <button type=\"button\" onclick=\"addDigit(6)\">6</button>
            <button type=\"button\" onclick=\"addDigit(7)\">7</button>
            <button type=\"button\" onclick=\"addDigit(8)\">8</button>
            <button type=\"button\" onclick=\"addDigit(9)\">9</button>
            <button type=\"button\" onclick=\"addDigit(0)\">0</button>
            <button type=\"button\" class=\"control\" onclick=\"deleteDigit()\">?</button>
            <button type=\"button\" class=\"control\" onclick=\"clearCode()\">Clear</button>
          </div>
          <div class=\"unlock-action\">
            <button class=\"btn btn-primary\" type=\"button\" onclick=\"checkPasscode()\">Unlock the journey</button>
            <p class=\"password-note\">Hint: It is a date wrapped in our most special memory.</p>
          </div>
        </div>
      </div>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'wrong.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Wrong Passcode</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"wrong-page\" data-page=\"wrong\">
  <div class=\"transition-overlay\"></div>
  <main class=\"page-shell\">
    <div class=\"glass-card wrong-card fade-in\">
      <h1>WRONG PASSCODE</h1>
      <div class=\"penguin-row\">
        <div class=\"penguin\">??</div>
        <div class=\"penguin\">??</div>
        <div class=\"penguin\">??</div>
      </div>
      <p>Are you sure you're my best friend? ??</p>
      <button class=\"btn btn-primary\" type=\"button\" onclick=\"transitionTo('index.html')\">TRY AGAIN ??</button>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'welcome.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Welcome</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"welcome-page\" data-page=\"welcome\">
  <div class=\"transition-overlay\"></div>
  <main class=\"page-shell\">
    <div class=\"glass-card welcome-card fade-in\">
      <h1>I WANT TO ANNOY YOU<br>FOR THE REST OF YOUR LIFE ??</h1>
      <p>Just a little page before the scrapbook opens. Wait for the next surprise...</p>
      <div class=\"character-pair\">??????</div>
      <p class=\"note\">Hold on to your heart, the journey continues in five seconds.</p>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'gifts.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Choose a Gift</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"gifts-page\" data-page=\"gifts\">
  <div class=\"transition-overlay\"></div>
  <main class=\"page-shell\">
    <div class=\"glass-card gifts-card fade-in\">
      <div class=\"gifts-topline\">
        <h1 class=\"section-title\">CHOOSE A GIFT ??</h1>
        <p class=\"section-subtitle\">Each gift opens another chapter of our friendship story.</p>
      </div>
      <div class=\"gifts-grid\">
        <div class=\"gift-card\" data-target=\"memory1.html\">
          <div class=\"gift-ribbon\"></div>
          <div class=\"gift-icon\">??</div>
          <div class=\"gift-title\">MEMORIES WE CREATED</div>
          <p class=\"gift-copy\">A soft collection of five moments that shaped us.</p>
        </div>
        <div class=\"gift-card\" data-target=\"memory2.html\">
          <div class=\"gift-ribbon\"></div>
          <div class=\"gift-icon\">???</div>
          <div class=\"gift-title\">MOMENTS I TREASURE</div>
          <p class=\"gift-copy\">A filmstrip of the laughter, comfort, and warmth we found.</p>
        </div>
        <div class=\"gift-card\" data-target=\"memory3.html\">
          <div class=\"gift-ribbon\"></div>
          <div class=\"gift-icon\">??</div>
          <div class=\"gift-title\">MY FAVORITE PERSON</div>
          <p class=\"gift-copy\">A premium page celebrating the person who makes life beautiful.</p>
        </div>
      </div>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'memory1.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Memories We Created</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"memory-page\" data-page=\"memory1\">
  <div class=\"transition-overlay\"></div>
  <main class=\"page-shell\">
    <div class=\"glass-card memory-card fade-in\">
      <div class=\"memory-header\">
        <h1 class=\"section-title\">MEMORIES WE CREATED ??</h1>
        <p class=\"section-subtitle\">A hanging photo rope filled with the first magical moments.</p>
      </div>
      <div class=\"rope-wall\">
        <div class=\"photo-hanger\">
          <div class=\"photo-frame\" style=\"--rotate:-8deg;\">
            <img src=\"photo3.jpg\" alt=\"The day everything changed\">
            <div class=\"photo-caption\">The day everything changed ??</div>
          </div>
          <div class=\"photo-frame\" style=\"--rotate:6deg;\">
            <img src=\"photo11.jpg\" alt=\"First unforgettable memory\">
            <div class=\"photo-caption\">Our first unforgettable memory ??</div>
          </div>
          <div class=\"photo-frame\" style=\"--rotate:-4deg;\">
            <img src=\"photo1.jpg\" alt=\"Favorite picture\">
            <div class=\"photo-caption\">Still one of my favorite pictures ??</div>
          </div>
          <div class=\"photo-frame\" style=\"--rotate:5deg;\">
            <img src=\"photo8.jpg\" alt=\"Partners in crime\">
            <div class=\"photo-caption\">Partners in crime ??</div>
          </div>
          <div class=\"photo-frame\" style=\"--rotate:-7deg;\">
            <img src=\"photo14.jpg\" alt=\"Proof that happiness exists\">
            <div class=\"photo-caption\">Proof that happiness exists ?</div>
          </div>
        </div>
        <div class=\"scrap-detail one\"></div>
        <div class=\"scrap-detail two\"></div>
        <div class=\"scrap-detail three\"></div>
      </div>
      <div class=\"scrap-label\">Vintage scrapbook diary</div>
      <div class=\"memory-footer\">
        <button class=\"btn btn-primary\" type=\"button\" onclick=\"transitionTo('memory2.html')\">Continue Journey ?</button>
      </div>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'memory2.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Moments I Treasure</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"memory-page\" data-page=\"memory2\">
  <div class=\"transition-overlay\"></div>
  <main class=\"page-shell\">
    <div class=\"glass-card memory-card fade-in\">
      <div class=\"memory-header\">
        <h1 class=\"section-title\">MOMENTS I TREASURE ??</h1>
        <p class=\"section-subtitle\">A film strip of snapshots that feel like small miracles.</p>
      </div>
      <div class=\"film-strip\">
        <div class=\"film-badge\">Photo Booth</div>
        <div class=\"film-frame\">
          <div class=\"film-photo\"><img src=\"photo5.jpg\" alt=\"photo5\"><div class=\"film-caption\">The laugh I never forget ??</div></div>
          <div class=\"film-photo\"><img src=\"photo15.jpg\" alt=\"photo15\"><div class=\"film-caption\">Every picture has a story ??</div></div>
          <div class=\"film-photo\"><img src=\"photo2.jpg\" alt=\"photo2\"><div class=\"film-caption\">The best company ever ??</div></div>
          <div class=\"film-photo\"><img src=\"photo10.jpg\" alt=\"photo10\"><div class=\"film-caption\">My comfort person ??</div></div>
          <div class=\"film-photo\"><img src=\"photo7.jpg\" alt=\"photo7\"><div class=\"film-caption\">One photo, thousand memories ?</div></div>
        </div>
      </div>
      <div class=\"memory-footer\">
        <button class=\"btn btn-primary\" type=\"button\" onclick=\"transitionTo('memory3.html')\">Continue ?</button>
      </div>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'memory3.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>My Favorite Person</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"memory-page\" data-page=\"memory3\">
  <div class=\"transition-overlay\"></div>
  <main class=\"page-shell\">
    <div class=\"glass-card memory-card fade-in\">
      <div class=\"memory-header\">
        <h1 class=\"section-title\">MY FAVORITE PERSON ??</h1>
        <p class=\"section-subtitle\">A premium journal page for the person who brightens every day.</p>
      </div>
      <div class=\"overlap-row\">
        <div class=\"polaroid\" style=\"--rotate:-6deg;\"><img src=\"photo6.jpg\" alt=\"photo6\"><div class=\"caption\">You make life beautiful ??</div></div>
        <div class=\"polaroid\" style=\"--rotate:5deg;\"><img src=\"photo4.jpg\" alt=\"photo4\"><div class=\"caption\">A memory worth keeping forever ??</div></div>
        <div class=\"polaroid\" style=\"--rotate:-4deg;\"><img src=\"photo12.jpg\" alt=\"photo12\"><div class=\"caption\">The smile that brightens my day ??</div></div>
        <div class=\"polaroid\" style=\"--rotate:6deg;\"><img src=\"photo9.jpg\" alt=\"photo9\"><div class=\"caption\">Forever one of my favorite moments ??</div></div>
        <div class=\"polaroid\" style=\"--rotate:-8deg;\"><img src=\"photo13.jpg\" alt=\"photo13\"><div class=\"caption\">My favorite chapter of life ??</div></div>
      </div>
      <div class=\"memory-footer\">
        <button class=\"btn btn-primary\" type=\"button\" onclick=\"transitionTo('letter.html')\">Read My Letter ?</button>
      </div>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'letter.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>To My Best Friend</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"letter-page\" data-page=\"letter\">
  <div class=\"transition-overlay\"></div>
  <main class=\"page-shell\">
    <div class=\"glass-card letter-card fade-in\">
      <h1 class=\"section-title\">To My Best Friend ??</h1>
      <div class=\"book-shell\">
        <div class=\"book\">
          <div class=\"book-cover\"></div>
          <div class=\"book-page\">
            <div class=\"page-side\">
              <h2>Special Photo</h2>
              <img src=\"special-photo.jpg\" alt=\"Special Photo\" class=\"special-photo\">
              <div class=\"letter-footnote\">A moment that felt like a warm hug.</div>
            </div>
            <div class=\"page-side\">
              <h2>Handwritten Letter</h2>
              <div id=\"letterText\" class=\"letter-copy\"></div>
              <div class=\"wax-seal\">??</div>
              <div class=\"dried-flower one\">??</div>
              <div class=\"dried-flower two\">??</div>
            </div>
          </div>
        </div>
      </div>
      <div class=\"envelope-area\">
        <div class=\"envelope\" onclick=\"transitionTo('final.html')\">
          <div class=\"envelope-label\">Open final surprise</div>
          <p class=\"letter-footnote\">Tap the envelope to continue.</p>
        </div>
      </div>
    </div>
  </main>
  <audio id=\"bgMusic\" loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/48/48-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
""",
    'final.html': """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Happy Birthday Bestie</title>
  <link rel=\"stylesheet\" href=\"styles.css\">
</head>
<body class=\"final-page\" data-page=\"final\">
  <div class=\"transition-overlay\"></div>
  <div class=\"starry-sky\"></div>
  <div class=\"balloons\">
    <div class=\"balloon\" style=\"left: 8%; animation-delay: 0s;\">??</div>
    <div class=\"balloon\" style=\"left: 25%; animation-delay: 0.4s;\">??</div>
    <div class=\"balloon\" style=\"left: 48%; animation-delay: 0.8s;\">??</div>
    <div class=\"balloon\" style=\"left: 71%; animation-delay: 1.2s;\">??</div>
    <div class=\"balloon\" style=\"left: 88%; animation-delay: 1.6s;\">??</div>
  </div>
  <canvas id=\"fireworkCanvas\" class=\"firework-canvas\"></canvas>
  <main class=\"page-shell\">
    <div class=\"glass-card final-card fade-in\">
      <h1>HAPPY BIRTHDAY BESTIE ??</h1>
      <p class=\"final-copy final-line\">Thank you for being part of my story.</p>
      <p class=\"final-copy final-line\">Thank you for every laugh.</p>
      <p class=\"final-copy final-line\">Thank you for every memory.</p>
      <p class=\"final-copy final-line\">Thank you for being YOU ??</p>
      <p class=\"final-copy\" style=\"margin-top: 1.6rem;\">No matter where life takes us, you will always be one of my most precious memories.</p>
      <div class=\"final-actions\">
        <button class=\"btn btn-primary\" type=\"button\" onclick=\"transitionTo('index.html')\">Replay Journey</button>
        <button class=\"btn btn-secondary\" type=\"button\" onclick=\"transitionTo('index.html')\">Back To Home</button>
      </div>
    </div>
  </main>
  <audio id=\"birthdaySong\" autoplay loop>
    <source src=\"https://assets.mixkit.co/active_storage/music/36/36-400.mp3\" type=\"audio/mpeg\">
  </audio>
  <script src=\"https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js\"></script>
  <script src=\"https://unpkg.com/aos@2.3.4/dist/aos.js\"></script>
  <script src=\"script.js\"></script>
</body>
</html>
"""
}
for name, content in files.items():
    Path(name).write_text(content, encoding='utf-8')
print('written', len(files), 'files')
