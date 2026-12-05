---
layout: page
title: Writing
permalink: /writing/
description: Field essays on AI tools, weekly dispatches, practitioner articles, and press coverage.
nav: true
nav_order: 4
---

## Field essays

I write [Will's AI Field Notes](https://willk30.substack.com) about using AI models, coding agents, and local tooling for real daily work. This list syncs from Substack automatically.

<ul class="entry-list" data-external-feed="true">
{% for e in site.data.writing.essays %}
  <li>
    <a class="entry-row" href="{{ e.url | escape }}">
      <time class="entry-date" datetime="{{ e.date | escape }}">{{ e.date | date: "%b %-d, %Y" }}</time>
      <span class="entry-content">
        <span class="entry-title">{{ e.title | escape }}</span>
        {% if e.subtitle %}<span class="entry-subtitle">{{ e.subtitle | escape }}</span>{% endif %}
      </span>
    </a>
  </li>
{% endfor %}
</ul>

<p class="inline-links feed-links">
  <a href="https://willk30.substack.com/s/field-essays">All field essays on Substack</a>
  <a href="https://willk30.substack.com/s/field-dispatches">Field dispatches archive</a>
</p>

## Recent field dispatches

Weekly roundups from the same Substack. The full archive lives on [Substack](https://willk30.substack.com/s/field-dispatches).

<ul class="entry-list" data-external-feed="true">
{% for e in site.data.writing.dispatches %}
  <li>
    <a class="entry-row" href="{{ e.url | escape }}">
      <time class="entry-date" datetime="{{ e.date | escape }}">{{ e.date | date: "%b %-d, %Y" }}</time>
      <span class="entry-content">
        <span class="entry-title">{{ e.title | escape }}</span>
      </span>
    </a>
  </li>
{% endfor %}
</ul>

## Press and coverage
{: #press-and-coverage}

<ul class="entry-list">
{% for m in site.data.writing.media %}
  <li class="entry-row entry-row-static">
    <time class="entry-date" datetime="{{ m.date }}">{{ m.date | date: "%b %-d, %Y" }}</time>
    <div class="entry-content">
      <div class="entry-title">{{ m.title }}</div>
      <p class="entry-desc">{{ m.description }}</p>
      {% if m.links %}
        <p class="inline-links">
          {% for l in m.links %}<a href="{{ l.url }}">{{ l.name }}</a>{% endfor %}
        </p>
      {% endif %}
    </div>
  </li>
{% endfor %}
</ul>

## Articles for practitioners

Two articles in *Army Sustainment* explain the load-planning models for military logistics planners. Full citations live on the [publications](/publications/) page.

- [Automating Combat Loading to Strengthen LSCO Readiness](https://www.army.mil/article/293624/automating_combat_loading_to_strengthen_lsco_readiness) (2026)
- [Automated Vessel Selection and Combat Load Planning](https://www.army.mil/article/280367/automated_vessel_selection_and_combat_load_planning) (2024)

## Profiles

- [Google Scholar](https://scholar.google.com/citations?user={{ site.scholar_userid }})
- [ORCID](https://orcid.org/{{ site.orcid_id }})
- [ResearchGate](https://www.researchgate.net/profile/{{ site.research_gate_profile }})
- [LinkedIn](https://www.linkedin.com/in/{{ site.linkedin_username }}/)
- [GitHub](https://github.com/{{ site.github_username }})
- [NPS OR roster](https://nps.edu/web/or/roster)
- [Substack]({{ site.substack_url }})
