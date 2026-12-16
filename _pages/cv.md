---
layout: page
permalink: /cv/
title: CV
nav: true
nav_order: 5
cv_pdf: assets/pdf/Pasin_Buakhaw_CV.pdf
---

{% capture cv_exists %}{% file_exists {{ page.cv_pdf }} %}{% endcapture %}
{% if cv_exists == 'true' %}

<p><a class="btn-cv" href="{{ page.cv_pdf | prepend: '/' | relative_url }}" download><i class="fa-solid fa-file-arrow-down"></i> Download CV (PDF)</a></p>
<object class="cv-embed" data="{{ page.cv_pdf | prepend: '/' | relative_url }}" type="application/pdf" aria-label="CV PDF">
  <p>Your browser cannot show the PDF here. <a href="{{ page.cv_pdf | prepend: '/' | relative_url }}">Open the CV</a>.</p>
</object>
{% else %}
<p class="todo">TODO(Pasin): add <code>{{ page.cv_pdf }}</code>. The download button and the embedded PDF appear automatically once the file is there.</p>
{% endif %}
