---
layout: cv
permalink: /cv/
title: CV
nav: true
nav_order: 6
cv_pdf: Kirschenman_CV.pdf
description: William Kirschenman, Military Assistant Professor of Operations Research at the Naval Postgraduate School.
---

<h3 class="cv-subhead">Journal articles</h3>
{% bibliography --query @*[keywords=refereed] %}

<h3 class="cv-subhead">Army Sustainment</h3>
{% bibliography --query @*[keywords=trade] %}

<h3 class="cv-subhead">Dissertation</h3>
{% bibliography --query @*[keywords=thesis] %}
