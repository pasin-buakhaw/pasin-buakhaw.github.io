---
layout: page
permalink: /blog/
title: Hobby
description: Trails, photos, games, anime, books and conference trips.
nav: true
nav_order: 4
---

<div class="filter-bar" role="toolbar" aria-label="Filter posts by category">
  <button type="button" class="sticker sticker-all is-active" data-filter="all" aria-pressed="true">All</button>
  {% for c in site.data.hobby_categories %}
    <button type="button" class="sticker sticker-{{ c.slug }}" data-filter="{{ c.slug }}" aria-pressed="false"><span aria-hidden="true">{{ c.emoji }}</span> {{ c.label }}</button>
  {% endfor %}
</div>

<div class="post-grid">
{% for post in site.posts %}
  {% assign cat = post.categories | first %}
  <article class="post-card" data-category="{{ cat }}">
    <a href="{{ post.url | relative_url }}" class="post-card-img" tabindex="-1" aria-hidden="true">
      {% if post.cover %}<img src="{{ post.cover | relative_url }}" alt="" loading="lazy">{% endif %}
    </a>
    <div class="post-card-body">
      {% include hobby_badge.liquid slug=cat %}
      <h2><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h2>
      <p class="post-card-date">{{ post.date | date: '%b %d, %Y' }}</p>
      <p>{{ post.description }}</p>
    </div>
  </article>
{% endfor %}
</div>

<script>
  // ponytail: client-side filter, fine for a few hundred posts; switch to category pages if the list gets long.
  (function () {
    var buttons = document.querySelectorAll(".filter-bar [data-filter]");
    var cards = document.querySelectorAll(".post-card");
    function apply(f) {
      if (!document.querySelector('.filter-bar [data-filter="' + f + '"]')) f = "all";
      buttons.forEach(function (b) {
        var on = b.dataset.filter === f;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on);
      });
      cards.forEach(function (c) {
        c.hidden = f !== "all" && c.dataset.category !== f;
      });
    }
    buttons.forEach(function (b) {
      b.addEventListener("click", function () {
        history.replaceState(null, "", b.dataset.filter === "all" ? location.pathname : "#" + b.dataset.filter);
        apply(b.dataset.filter);
      });
    });
    // badges inside cards link to /blog/#slug
    document.querySelectorAll(".post-card .sticker").forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        history.replaceState(null, "", "#" + a.dataset.filter);
        apply(a.dataset.filter);
      });
    });
    apply(location.hash.slice(1) || "all");
  })();
</script>
