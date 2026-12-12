---
layout: page
title: Talks
permalink: /talks/
description: Seminars, conference talks, posters and slides on packing, load planning and visualization.
nav: true
nav_order: 5
---

{% assign today = site.time | date: "%Y-%m-%d" %}
{% assign talks = site.data.talks | sort: "date" | reverse | group_by: "year" %}
{% for group in talks %}
<section class="spread">
  <h2>{{ group.name }}</h2>
  <div>
  {% for t in group.items %}
    <article class="entry-block">
      <h3>{{ t.title }}</h3>
      <p class="entry-meta">{{ t.when }} · {{ t.event }}{% if t.location %} · {{ t.location }}{% endif %}{% if t.date > today %} · Upcoming{% endif %}</p>
      {% if t.coauthors %}<p class="entry-meta">With {{ t.coauthors }}</p>{% endif %}
      {% if t.award %}<p>{{ t.award }}</p>{% endif %}
      {% if t.links %}
      <p class="inline-links">
        {% for l in t.links %}<a href="{{ l.url }}">{{ l.name }} {% include icons.liquid name="out" %}</a>{% endfor %}
      </p>
      {% endif %}
    </article>
  {% endfor %}
  </div>
</section>
{% endfor %}
