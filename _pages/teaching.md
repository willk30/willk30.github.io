---
layout: page
title: Teaching
permalink: /teaching/
description: Courses I teach at NPS, workshops taught elsewhere, and current master's thesis advising.
nav: true
nav_order: 3
---

At NPS I teach in the Operations Research Department's computational methods sequence. Students learn how to pull messy data, structure and store it, automate repetitive analysis, and run serious workloads on remote HPC and GPU systems. We also use AI coding assistants alongside explicit verification habits so students catch fabricated code or bad assumptions before trusting an output.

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

I am currently advising or serving as second reader for these NPS master's theses:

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

If you are an NPS student looking for a thesis topic in optimization, computational methods, defense logistics, or applied AI workflows, email me with a short note on what interests you and the courses you have completed so far.
