---
layout: about
title: Home
permalink: /
description: Will Kirschenman, Assistant Professor of Operations Research at the Naval Postgraduate School in Monterey.

profile:
  image: prof_pic.jpg

news: true
---

# From the Army to NPS

I am an Assistant Professor in the [Operations Research Department](https://nps.edu/web/or) at the Naval Postgraduate School in Monterey. I teach computational methods, advise master's students, and serve as Program Officer for the Data Science and AI certificates, after earning my Ph.D. at NC State in 2026 and spending 15 years as an Army engineer and operations research analyst.

My research spans prioritized packing and combat load planning, GPU-accelerated optimization on NPS clusters, and weight-space analysis for open-weight language models. I also write [Will's AI Field Notes](https://willk30.substack.com), covering how models and coding agents hold up in everyday work.

## Selected work

<ul class="work-list">
  <li class="work-item">
    <div class="work-title"><a href="https://doi.org/10.1016/j.omega.2026.103638">Enhancing Military Load Planning: A Prioritized 2-D Orthogonal Packing Approach</a></div>
    <div class="inline-links work-meta">
      <span>Omega, 2026</span>
      <a href="https://doi.org/10.31224/6041">Preprint</a>
      <a href="https://doi.org/10.5061/dryad.vt4b8gv5z">Data and code</a>
    </div>
  </li>

  <li class="work-item">
    <div class="work-title"><a href="https://doi.org/10.1002/nav.70087">The 2-D Orthogonal Packing Problem with Multiple Levels of Prioritization: A Spatial Optimization Perspective</a></div>
    <div class="inline-links work-meta">
      <span>Naval Research Logistics, 2026</span>
      <a href="https://doi.org/10.31224/4647">Preprint</a>
      <a href="https://doi.org/10.5061/dryad.8pk0p2p1z">Data and code</a>
    </div>
  </li>

  {% assign latest_essay = site.data.writing.essays.first %}
  {% if latest_essay %}
  <li class="work-item" data-external-feed="true">
    <div class="work-title"><a href="{{ latest_essay.url | escape }}">{{ latest_essay.title | escape }}</a></div>
    {% if latest_essay.subtitle %}<div class="work-subtitle">{{ latest_essay.subtitle | escape }}</div>{% endif %}
    <div class="inline-links work-meta">
      <span>Field essay, {{ latest_essay.date | date: "%b %-d, %Y" }}</span>
      <a href="{{ '/writing/' | relative_url }}">All writing</a>
    </div>
  </li>
  {% endif %}
</ul>

## My path

<dl class="path-list">
  <dt>2026 to present</dt>
  <dd><strong>Assistant Professor</strong>, Operations Research Department, Naval Postgraduate School</dd>

  <dt>2026</dt>
  <dd><strong>Ph.D. in Operations Research</strong>, North Carolina State University</dd>

  <dt>2020 to 2023</dt>
  <dd><strong>Combat Operations Analyst</strong>, Army Futures Command TRAC, White Sands Missile Range</dd>

  <dt>2010 to 2020</dt>
  <dd><strong>U.S. Army Engineer Officer</strong>, company command, brigade planning, and West Point B.S.</dd>
</dl>
