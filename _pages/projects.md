---
layout: page
title: Projects
permalink: /projects/
description:
nav: true
nav_order: 3
---

<div class="project-grid">
{% assign sorted_projects = site.projects | sort: "importance" %}
{% for project in sorted_projects %}
  <article class="project-card">
    <a class="project-img" href="{{ project.url | relative_url }}" tabindex="-1" aria-hidden="true">
      {% if project.img %}
        <img src="{{ project.img | relative_url }}" alt="" loading="lazy">
      {% else %}
        <span class="img-todo">TODO(Pasin): image</span>
      {% endif %}
    </a>
    <div class="project-body">
      <h2><a href="{{ project.url | relative_url }}">{{ project.title }}</a></h2>
      {% if project.when %}<p class="project-when">{{ project.when }}</p>{% endif %}
      <p>{{ project.description }}</p>
      <ul class="interest-tags small">{% for t in project.tags %}<li>{{ t }}</li>{% endfor %}</ul>
      {% if project.links %}
        <p class="project-links">
          {% for l in project.links %}<a class="btn-link" href="{{ l.url }}">{{ l.name }}</a>{% endfor %}
        </p>
      {% endif %}
    </div>
  </article>
{% endfor %}
</div>
