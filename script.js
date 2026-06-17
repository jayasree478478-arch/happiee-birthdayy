// ========== STATE & CONSTANTS ==========
const page = document.body.dataset.page || '';
let passcode = '';
const correctCode = '1906';

// ========== INITIALIZATION ==========
document.addEventListener('DOMContentLoaded', function() {
  setTimeout(() => initPage(), 100);
});

function initPage() {
  const overlay = document.querySelector('.transition-overlay');
  if (overlay) {
    overlay.classList.add('hidden');
  }

  if (page === 'welcome') {
    setTimeout(() => transitionTo('gifts.html'), 4000);
  }

  if (page === 'final') {
    createBalloons();
    createFireworks();
  }

  if (page === 'letter') {
    const letterText = document.getElementById('letterText');
    if (letterText) {
      typeWriter(letterText, LETTER_CONTENT, 40);
    }
  }
}

// ========== PASSCODE LOGIC ==========
function updatePasscode() {
  const display = document.getElementById('passcodeDisplay');
  if (!display) return;

  const dots = display.querySelectorAll('.passcode-dot');
  dots.forEach((dot, i) => {
    if (i < passcode.length) {
      dot.textContent = '●';
      dot.style.color = '#FACC15';
    } else {
      dot.textContent = '*';
      dot.style.color = '#FACC15';
    }
  });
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
  if (passcode === correctCode) {
    transitionTo('welcome.html');
  } else {
    transitionTo('wrong.html');
  }
}

// ========== KEYBOARD SUPPORT ==========
document.addEventListener('keypress', (e) => {
  if (page === 'password') {
    const key = e.key;
    if (/[0-9]/.test(key)) {
      addDigit(key);
    } else if (key === 'Enter' && passcode.length === 4) {
      checkPasscode();
    }
  }
});

document.addEventListener('keydown', (e) => {
  if (page === 'password' && e.key === 'Backspace') {
    e.preventDefault();
    deleteDigit();
  }
});

// ========== PAGE TRANSITIONS ==========
function transitionTo(url) {
  const overlay = document.querySelector('.transition-overlay');
  if (overlay) {
    overlay.classList.remove('hidden');
    setTimeout(() => {
      window.location.href = url;
    }, 600);
  } else {
    window.location.href = url;
  }
}

// ========== LETTER PAGE CONTENT ==========
const LETTER_CONTENT = `Happy Birthday pa💞.... 
Epavum happy yah iru... 
Nalla sapdu😺.... 
Health ah parthuko🫠.... 
focus on ur career 💪🏼... 
Unaku ena Venum nalum kelu na iruken... 
Don't hesitate to ask me ☺️..... 
I need to see ur success, for that I pray to god 🫶🏼.... 
Apro ethunalum open ah sollu.... 
Happiness ah irunthalum sari sadness sa irunthalum serii.... 
Manasukullaiye vachi yosikatha🫂... 
Unakaga na epavum irupen🥰😘.... 

Happy Birthday Batman🫂...
Happy birthday leobass🤩...
Happy birthday my best friend🤩...`;

function typeWriter(element, text, speed) {
  let i = 0;
  element.textContent = '';

  function type() {
    if (i < text.length) {
      element.textContent += text.charAt(i);
      i++;
      setTimeout(type, speed);
    }
  }

  type();
}

// ========== FINAL PAGE - BALLOONS ==========
function createBalloons() {
  const container = document.querySelector('.balloons-container');
  if (!container) return;

  const emojis = ['🎈', '🎉', '⭐', '🎊'];
  const positions = [10, 25, 50, 75, 90];

  positions.forEach((pos, idx) => {
    const balloon = document.createElement('div');
    balloon.className = 'balloon';
    balloon.textContent = emojis[idx % emojis.length];
    balloon.style.left = pos + '%';
    balloon.style.animationDelay = (idx * 0.8) + 's';
    container.appendChild(balloon);
  });
}

// ========== FINAL PAGE - FIREWORKS ==========
function createFireworks() {
  const canvas = document.getElementById('fireworksCanvas');
  if (!canvas) return;

  const ctx = canvas.getContext('2d');
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;

  const particles = [];

  class Particle {
    constructor(x, y, hue) {
      const angle = Math.random() * Math.PI * 2;
      const velocity = Math.random() * 8 + 3;

      this.x = x;
      this.y = y;
      this.vx = Math.cos(angle) * velocity;
      this.vy = Math.sin(angle) * velocity;
      this.hue = hue;
      this.life = 100;
      this.size = Math.random() * 4 + 2;
    }

    update() {
      this.x += this.vx;
      this.y += this.vy;
      this.vy += 0.1;
      this.life -= 1.2;
    }

    draw(ctx) {
      ctx.globalAlpha = this.life / 100;
      ctx.fillStyle = `hsl(${this.hue}, 100%, 60%)`;
      ctx.beginPath();
      ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  function burst(x, y) {
    const hue = 210 + Math.random() * 60;
    for (let i = 0; i < 40; i++) {
      particles.push(new Particle(x, y, hue));
    }
  }

  function animate() {
    ctx.fillStyle = 'rgba(2, 6, 23, 0.1)';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.globalAlpha = 1;

    for (let i = particles.length - 1; i >= 0; i--) {
      const p = particles[i];
      p.update();
      p.draw(ctx);

      if (p.life <= 0) {
        particles.splice(i, 1);
      }
    }

    if (particles.length > 0) {
      requestAnimationFrame(animate);
    }
  }

  animate();

  let launchCount = 0;
  const interval = setInterval(() => {
    if (launchCount > 20) {
      clearInterval(interval);
      return;
    }

    const x = Math.random() * canvas.width * 0.8 + canvas.width * 0.1;
    const y = Math.random() * canvas.height * 0.5 + canvas.height * 0.2;
    burst(x, y);
    launchCount++;
  }, 300);

  window.addEventListener('resize', () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  });
}
