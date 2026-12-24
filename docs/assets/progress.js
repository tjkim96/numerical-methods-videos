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
  window.addEventListener("pageshow", render);
  window.addEventListener("storage", render);
  render();
})();
