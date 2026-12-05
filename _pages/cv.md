---
layout: cv
permalink: /cv/
title: CV
nav: true
nav_order: 6
cv_pdf: Kirschenman_CV.pdf
description: Curriculum vitae, updated December 2026. Download the PDF or print this page.
---

<h3 class="cv-subhead">Refereed journal articles</h3>
{% bibliography --query @*[keywords=refereed] %}

<h3 class="cv-subhead">Trade publications</h3>
{% bibliography --query @*[keywords=trade] %}

<h3 class="cv-subhead">Dissertation</h3>
{% bibliography --query @*[keywords=thesis] %}
