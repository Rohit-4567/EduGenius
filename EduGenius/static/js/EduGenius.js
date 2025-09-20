// Frontend JS here
// ====== Navigation JS ======
document.addEventListener("DOMContentLoaded", () => {
  const menuBtn = document.querySelector(".btn"); // Mobile menu button
  const menu = document.querySelector(".menu");   // Menu links container

  if (!menuBtn) console.error("Navigation button (.btn) not found!");
  if (!menu) console.error("Menu container (.menu) not found!");

  if (menuBtn && menu) {
    menuBtn.addEventListener("click", () => {
      try {
        if (menu.style.display === "flex") {
          menu.style.display = "none";
        } else {
          menu.style.display = "flex";
          menu.style.flexDirection = "column";
          menu.style.gap = "1rem";
          menu.style.marginTop = "1rem";
        }
      } catch (err) {
        console.error("Error toggling menu:", err);
      }
    });
  }
});

// ===== Hero Section Buttons =====
document.addEventListener("DOMContentLoaded", () => {
  const demoBtn = document.querySelector(".hero-button1");
  const heroImg = document.querySelector(".hero-img");

  if (!demoBtn) console.warn("Hero demo button (.hero-button1) not found!");
  if (!heroImg) console.warn("Hero image (.hero-img) not found!");

  if (demoBtn) {
    demoBtn.addEventListener("click", () => {
      try {
        alert("Demo video will play here! 🎬");
      } catch (err) {
        console.error("Error on demo button click:", err);
      }
    });

    demoBtn.addEventListener("mouseenter", () => demoBtn.style.transform = "scale(1.05)");
    demoBtn.addEventListener("mouseleave", () => demoBtn.style.transform = "scale(1)");
  }

  if (heroImg) {
    heroImg.addEventListener("mouseenter", () => heroImg.style.animationPlayState = "paused");
    heroImg.addEventListener("mouseleave", () => heroImg.style.animationPlayState = "running");
  }
});

// ===== Features & Subjects Fade-in =====
function setupFadeIn(selector, className = "fade-in") {
  const elements = document.querySelectorAll(selector);
  if (elements.length === 0) console.warn(`No elements found for selector: ${selector}`);
  
  const observer = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if(entry.isIntersecting){
        try {
          entry.target.classList.add(className);
          observer.unobserve(entry.target);
        } catch (err) {
          console.error(`Error adding ${className} to element:`, err);
        }
      }
    });
  }, { threshold: 0.2 });

  elements.forEach(el => observer.observe(el));
}

document.addEventListener("DOMContentLoaded", () => {
  setupFadeIn(".feature-card");
  setupFadeIn(".subject-card");
});

// ===== AI Chat Bot =====
document.addEventListener("DOMContentLoaded", () => {
  const chatBody = document.getElementById("chatBody");
  const chatInput = document.getElementById("chatInput");
  const sendBtn = document.getElementById("sendBtn");

  if (!chatBody || !chatInput || !sendBtn) {
    console.error("Chat elements missing:", { chatBody, chatInput, sendBtn });
    return;
  }

  function addMessage(text, sender = "user") {
    try {
      const msg = document.createElement("div");
      msg.classList.add("ai-message", sender);
      msg.innerText = text;
      chatBody.appendChild(msg);
      chatBody.scrollTop = chatBody.scrollHeight;
      return msg;
    } catch (err) {
      console.error("Error adding chat message:", err);
    }
  }

  function addTyping() {
    try {
      const typing = document.createElement("div");
      typing.classList.add("ai-message", "bot", "typing");
      typing.innerHTML = `<span></span><span></span><span></span>`;
      chatBody.appendChild(typing);
      chatBody.scrollTop = chatBody.scrollHeight;
      return typing;
    } catch (err) {
      console.error("Error adding typing indicator:", err);
    }
  }

  sendBtn.addEventListener("click", () => {
    const text = chatInput.value.trim();
    if (!text) {
      console.warn("User tried to send empty message");
      return;
    }

    addMessage(text, "user");
    chatInput.value = "";

    const typingIndicator = addTyping();
    setTimeout(() => {
      try {
        typingIndicator.remove();
         addMessage("🤖 Thanks for asking! (This is a demo reply) Please click 'Try AI Assistant Now' to chat with the real bot.", "bot");
      } catch (err) {
        console.error("Error during bot reply:", err);
      }
    }, 2000);
  });

  chatInput.addEventListener("keypress", e => {
    if (e.key === "Enter") {
      e.preventDefault();
      sendBtn.click();
    }
  });
});

// ===== Testimonials =====
document.addEventListener("DOMContentLoaded", () => {
  const cards = document.querySelectorAll(".testimonial-card");
  if (cards.length === 0) console.warn("No testimonial cards found!");

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) entry.target.classList.add("show");
    });
  }, { threshold: 0.2 });

  cards.forEach(card => observer.observe(card));

  let index = 0;
  setInterval(() => {
    try {
      cards.forEach(c => c.style.opacity = "0.6");
      cards[index].style.opacity = "1";
      index = (index + 1) % cards.length;
    } catch (err) {
      console.error("Error during testimonial highlight:", err);
    }
  }, 4000);
});

// ===== CTA Ripple Effect =====
document.querySelectorAll(".cta-btn").forEach(btn => {
  btn.addEventListener("click", function (e) {
    try {
      let ripple = document.createElement("span");
      ripple.classList.add("ripple");
      this.appendChild(ripple);

      let x = e.clientX - e.target.getBoundingClientRect().left;
      let y = e.clientY - e.target.getBoundingClientRect().top;

      ripple.style.left = `${x}px`;
      ripple.style.top = `${y}px`;

      setTimeout(() => ripple.remove(), 600);
    } catch (err) {
      console.error("Error creating ripple effect:", err);
    }
  });
});

// ===== Footer Animation =====
const footerItems = document.querySelectorAll(".footer-grid > div");
if (footerItems.length === 0) console.warn("Footer items not found!");

window.addEventListener("scroll", () => {
  footerItems.forEach((item) => {
    try {
      const rect = item.getBoundingClientRect();
      if (rect.top < window.innerHeight - 100) {
        item.style.opacity = "1";
        item.style.transform = "translateY(0)";
      }
    } catch (err) {
      console.error("Error animating footer item:", err);
    }
  });
});

// Initial hidden state
footerItems.forEach((item) => {
  try {
    item.style.opacity = "0";
    item.style.transform = "translateY(40px)";
    item.style.transition = "all 0.8s ease";
  } catch (err) {
    console.error("Error setting initial footer state:", err);
  }
});


// video

 function openModal() {
    document.getElementById("videoModal").style.display = "flex";
  }

  function closeModal() {
    let modal = document.getElementById("videoModal");
    let video = document.getElementById("demoVideo");
    
    modal.style.display = "none";    // modal close
    video.pause();                   // video pause
    video.currentTime = 0;           // reset video
  }