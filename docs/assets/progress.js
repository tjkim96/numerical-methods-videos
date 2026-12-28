(function () {
  var KEY = "me2004-progress";
  var memory = [];
  function load() {
    try { var saved = JSON.parse(localStorage.getItem(KEY)); if (Array.isArray(saved)) return saved.map(function (id) { return id.replace(/^r:\d+:/, "r:"); }); } catch (e) {}
    return memory;
  }
  function save(ids) {
    memory = ids;
    try { localStorage.setItem(KEY, JSON.stringify(ids)); } catch (e) {}
  }
  var boxes = Array.prototype.slice.call(document.querySelectorAll("input[data-id]"));
  function count(el, ids, done) {
    var n = ids.filter(function (id) { return done.indexOf(id) !== -1; }).length;
    el.textContent = n + " of " + ids.length + " completed";
    el.style.setProperty("--done", ids.length ? n / ids.length : 0);
  }
  function render() {
    var done = load();
    boxes.forEach(function (box) {
      box.checked = done.indexOf(box.dataset.id) !== -1;
      box.parentNode.classList.toggle("done", box.checked);
    });
    var page = document.querySelector("[data-page-progress]");
    if (page) count(page, boxes.map(function (b) { return b.dataset.id; }), done);
    document.querySelectorAll("[data-ids]").forEach(function (el) { count(el, JSON.parse(el.dataset.ids), done); });
  }
  boxes.forEach(function (box) {
    box.addEventListener("change", function () {
      var ids = load().filter(function (id) { return id !== box.dataset.id; });
      if (box.checked) ids.push(box.dataset.id);
      save(ids);
      render();
    });
  });
  var reset = document.getElementById("reset-progress");
  if (reset) reset.addEventListener("click", function () {
    if (confirm("Clear all your checkmarks?")) { save([]); render(); }
  });
  // Home page: show one schedule at a time and remember the choice
  var picks = Array.prototype.slice.call(document.querySelectorAll("[data-show]"));
  function show(id) {
    picks.forEach(function (b) {
      var on = b.dataset.show === id;
      b.setAttribute("aria-pressed", String(on));
      document.getElementById(b.dataset.show).hidden = !on;
    });
    try { localStorage.setItem("nm-schedule", id); } catch (e) {}
  }
  function fromHash() {
    var id = location.hash.slice(1);
    if (picks.some(function (b) { return b.dataset.show === id; })) { show(id); document.getElementById("schedule").scrollIntoView(); }
  }
  if (picks.length) {
    var last = null;
    try { last = localStorage.getItem("nm-schedule"); } catch (e) {}
    show(last === "weeks-15" ? last : "weeks-6");
    picks[0].parentNode.hidden = false;
    picks.forEach(function (b) { b.addEventListener("click", function () { show(b.dataset.show); }); });
    window.addEventListener("hashchange", fromHash);
    fromHash();
  }
  // Contents sidebar: open by default on wide screens (choice remembered), a drawer on small ones
  var root = document.documentElement, toggle = document.getElementById("nav-toggle"), side = document.getElementById("sidebar");
  var small = window.matchMedia("(max-width:900px)");
  function isOpen() { return small.matches ? root.classList.contains("nav-open") : !root.classList.contains("nav-closed"); }
  function sync() { toggle.setAttribute("aria-expanded", String(isOpen())); }
  function reveal() {
    var here = side.querySelector(".active");
    if (here && here.offsetTop > side.clientHeight - 60) side.scrollTop = here.offsetTop - side.clientHeight / 2;
  }
  function setOpen(open) {
    if (small.matches) root.classList.toggle("nav-open", open);
    else {
      root.classList.toggle("nav-closed", !open);
      try { localStorage.setItem("nm-sidebar", open ? "open" : "closed"); } catch (e) {}
    }
    sync();
    if (open) reveal();
  }
  toggle.addEventListener("click", function () { setOpen(!isOpen()); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && small.matches && isOpen()) { setOpen(false); toggle.focus(); }
  });
  document.addEventListener("click", function (e) {
    if (small.matches && isOpen() && !side.contains(e.target) && !toggle.contains(e.target)) setOpen(false);
  });
  small.addEventListener("change", function () { root.classList.remove("nav-open"); sync(); });
  reveal();
  sync();
  // Remember which schedule lists the reader closed
  var groups = Array.prototype.slice.call(side.querySelectorAll("[data-group]"));
  groups.forEach(function (g) {
    g.addEventListener("toggle", function () {
      var closed = groups.filter(function (d) { return !d.open; }).map(function (d) { return d.dataset.group; });
      try { localStorage.setItem("nm-groups", JSON.stringify(closed)); } catch (e) {}
    });
  });
  // Small screens: close the Links menu once a link is chosen
  var links = document.getElementById("top-links");
  links.addEventListener("click", function (e) {
    if (e.target.closest("a") && links.hidePopover && links.matches(":popover-open")) links.hidePopover();
  });
  window.addEventListener("pageshow", render);
  window.addEventListener("storage", render);
  render();
})();
