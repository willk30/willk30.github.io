---
layout: page
title: Teaching
permalink: /teaching/
description: Courses I teach at NPS, workshops taught elsewhere, and current master's thesis advising.
nav: true
nav_order: 3
---

I teach in the computational methods sequence in the Operations Research Department at NPS. Students learn how to pull messy data, structure and store it, automate analysis, and run heavier jobs on remote HPC and GPU systems. We also use coding agents alongside verification habits so students catch bad code and flawed assumptions early.

## Naval Postgraduate School

{% for c in site.data.teaching.nps %}
<article class="entry-block">
  <h3>{{ c.code }}: {{ c.title }}</h3>
  <p class="entry-meta">{{ c.role }} · {{ c.terms }}</p>
  <p>{{ c.description }}</p>
  {% if c.links %}
    <p class="inline-links">
      {% for l in c.links %}
        <a href="{{ l.url }}">{{ l.name }}</a>
      {% endfor %}
    </p>
  {% endif %}
</article>
{% endfor %}

## North Carolina State University

{% for c in site.data.teaching.ncsu %}
<article class="entry-block">
  <h3>{{ c.code }}: {{ c.title }}</h3>
  <p class="entry-meta">{{ c.role }} · {{ c.terms }}</p>
  <p>{{ c.description }}</p>
  {% if c.links %}
    <p class="inline-links">
      {% for l in c.links %}
        <a href="{{ l.url }}">{{ l.name }}</a>
      {% endfor %}
    </p>
  {% endif %}
</article>
{% endfor %}

## Thesis advising

Current NPS master's thesis students:

<ul class="advising-list">
{% for adv in site.data.advising %}
  <li class="advising-item">
    <div class="advising-who">
      <span class="advising-student">{{ adv.rank_name }}</span>, {{ adv.service }}
      <span class="advising-meta">{{ adv.role }} · {{ adv.term }}</span>
    </div>
    <div class="advising-topic">{{ adv.title }}</div>
  </li>
{% endfor %}
</ul>

## For prospective NPS students

If you are looking for a thesis topic in optimization, computational methods, defense logistics, or applied AI workflows, email me with what interests you and the courses you have taken so far.
