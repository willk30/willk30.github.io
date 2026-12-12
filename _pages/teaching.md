---
layout: page
title: Teaching
permalink: /teaching/
description: Computational methods, Python and thesis advising at the Naval Postgraduate School, plus workshops at NC State.
nav: true
nav_order: 3
---

<section class="spread" id="naval-postgraduate-school">
  <h2>Naval Postgraduate School</h2>
  <div>{% include courses.liquid courses=site.data.teaching.nps %}</div>
</section>
<section class="spread" id="thesis-advising">
  <h2>Thesis advising</h2>
  <div>
    <p>If you're considering a thesis in optimization, logistics or applied AI, <a href="mailto:{{ site.email | encode_email }}">email me</a> with a question you'd like to work on and the courses you've taken.</p>
    <ul class="advisees">
      {% for adv in site.data.advising %}
        <li>
          <h3>{{ adv.rank_name }}</h3>
          <p class="entry-meta">{{ adv.service }} · {{ adv.role }} · {{ adv.term }}</p>
          <p>{{ adv.title }}</p>
        </li>
      {% endfor %}
    </ul>
  </div>
</section>
<section class="spread" id="north-carolina-state-university">
  <h2>NC State</h2>
  <div>{% include courses.liquid courses=site.data.teaching.ncsu %}</div>
</section>
