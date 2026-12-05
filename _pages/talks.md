---
layout: page
title: Talks
permalink: /talks/
description: Award lectures, invited seminars, conference talks, and posters.
nav: true
nav_order: 5
---

{% assign today = site.time | date: "%Y-%m-%d" %}
{% assign talks = site.data.talks | sort: "date" | reverse %}
{% assign years = talks | map: "year" | uniq %}
<div class="talks">
{% for year in years %}
  <h2 class="year-heading">{{ year }}</h2>
  {% for t in talks %}
    {% if t.year == year %}
    <article class="entry-block">
      <h3>{{ t.title }}</h3>
      <p class="entry-meta">{{ t.type }} · {{ t.event }}{% if t.location %}, {{ t.location }}{% endif %}{% if t.when %} · {{ t.when }}{% endif %}{% if t.date > today %} · Upcoming{% endif %}</p>
      {% if t.award %}<p class="entry-award">{{ t.award }}</p>{% endif %}
      {% if t.coauthors %}<p class="entry-meta">with {{ t.coauthors }}</p>{% endif %}
      {% if t.links %}
      <p class="inline-links">
        {% for l in t.links %}<a href="{{ l.url }}">{{ l.name }}</a>{% endfor %}
      </p>
      {% endif %}
    </article>
    {% endif %}
  {% endfor %}
{% endfor %}
</div>
