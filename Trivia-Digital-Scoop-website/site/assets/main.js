(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // Sticky header + mobile menu
  const nav = $("#nav"), menu = $("#menu"), burger = $(".burger");
  const onScroll = () => nav.classList.toggle("scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const setMenu = open => {
    menu.classList.toggle("open", open);
    burger.setAttribute("aria-expanded", open);
    burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    document.body.style.overflow = open ? "hidden" : "";
  };
  burger.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
  menu.addEventListener("click", e => e.target.closest("a") && setMenu(false));
  addEventListener("keydown", e => e.key === "Escape" && setMenu(false));
  matchMedia("(min-width:1041px)").addEventListener("change", () => setMenu(false));

  // Reveal on scroll and highlight current section
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(entries => entries.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    }), { threshold: 0.08 });
    $$(".reveal").forEach(el => io.observe(el));

    const spy = new IntersectionObserver(entries => entries.forEach(e => {
      if (e.isIntersecting) $$("a:not(.btn)", menu).forEach(a => a.classList.toggle("active", a.hash === "#" + e.target.id));
    }), { rootMargin: "-45% 0px -50% 0px" });
    $$("main > section[id]").forEach(s => spy.observe(s));
  } else {
    $$(".reveal").forEach(el => el.classList.add("in"));
  }

  // Portfolio filter
  $$(".filters button").forEach(btn => btn.addEventListener("click", () => {
    $$(".filters button").forEach(b => b.setAttribute("aria-pressed", b === btn));
    $$(".work").forEach(w => w.hidden = btn.dataset.filter !== "all" && w.dataset.cat !== btn.dataset.filter);
  }));

  // Service buttons pre-select the service in the form
  $$("[data-service]").forEach(a => a.addEventListener("click", () => {
    $("#service").value = a.dataset.service.replace(/&amp;/g, "&");
  }));

  // Contact form
  const form = $("#form"), status = $("#status"), submit = $("[type=submit]", form);
  const rules = {
    name: v => v.length >= 2 ? "" : "Please enter your name.",
    phone: v => /^\+?[\d\s\-()]{7,20}$/.test(v) && v.replace(/\D/g, "").length >= 7 ? "" : "Please enter a valid phone number.",
    email: v => !v || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? "" : "Please check the email address.",
    message: v => v.length >= 10 ? "" : "Please write at least 10 characters."
  };
  const check = name => {
    const field = form.elements[name], msg = rules[name](field.value.trim());
    field.setAttribute("aria-invalid", !!msg);
    field.parentElement.querySelector("em").textContent = msg;
    return !msg;
  };
  const validate = () => {
    const bad = Object.keys(rules).filter(n => !check(n));
    if (bad.length) form.elements[bad[0]].focus();
    return !bad.length;
  };
  Object.keys(rules).forEach(n => form.elements[n].addEventListener("input", () => {
    if (form.elements[n].getAttribute("aria-invalid") === "true") check(n);
  }));
  const say = (text, type) => { status.textContent = text; status.className = "status " + type; };

  form.addEventListener("submit", async e => {
    e.preventDefault();
    say("", "");
    if (!validate()) return;
    if (form.elements._honey.value) return; // bot
    submit.disabled = true;
    submit.textContent = "Sending…";
    const stop = new AbortController(), timer = setTimeout(() => stop.abort(), 15000);
    try {
      const res = await fetch(form.action.replace("formsubmit.co/", "formsubmit.co/ajax/"), {
        method: "POST",
        headers: { Accept: "application/json" },
        body: new FormData(form),
        signal: stop.signal
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok || String(data.success) !== "true") throw new Error(data.message || "Not accepted");
      form.reset();
      say("Thank you. Your enquiry has been sent and we will get back to you.", "ok");
    } catch (err) {
      say("Sorry, the message could not be sent. Please use the WhatsApp button or call +977 980-2059352.", "err");
    } finally {
      clearTimeout(timer);
      submit.disabled = false;
      submit.textContent = "Send enquiry";
    }
  });

  $("#wa-send").addEventListener("click", () => {
    say("", "");
    if (!validate()) return;
    const f = form.elements;
    const text = `Hello Trivia Digital Scoop,\nName: ${f.name.value.trim()}\nPhone: ${f.phone.value.trim()}\nService: ${f.service.value}\n\n${f.message.value.trim()}`;
    open("https://wa.me/9779802059352?text=" + encodeURIComponent(text), "_blank", "noopener");
  });

  $("#year").textContent = new Date().getFullYear();
})();
