---
layout: page
title: Writing
permalink: /writing/
description: Practitioner articles, press coverage, and Substack notes.
nav: true
nav_order: 4
---

## Articles for practitioners

Two articles in *Army Sustainment* explain the load-planning models for military logistics planners. Full citations live on the [publications](/publications/) page.

- [Automating Combat Loading to Strengthen LSCO Readiness](https://www.army.mil/article/293624/automating_combat_loading_to_strengthen_lsco_readiness) (2026)
- [Automated Vessel Selection and Combat Load Planning](https://www.army.mil/article/280367/automated_vessel_selection_and_combat_load_planning) (2024)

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

## Substack

I also write [Will's AI Field Notes](https://willk30.substack.com) on Substack about AI models, coding agents, and local tooling.

### Recent essays

<ul class="entry-list" data-external-feed="true">
{% for e in site.data.writing.essays limit: 3 %}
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

### Recent dispatches

<ul class="entry-list" data-external-feed="true">
{% for e in site.data.writing.dispatches limit: 3 %}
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

## Profiles

- [Google Scholar](https://scholar.google.com/citations?user={{ site.scholar_userid }})
- [ORCID](https://orcid.org/{{ site.orcid_id }})
- [ResearchGate](https://www.researchgate.net/profile/{{ site.research_gate_profile }})
- [LinkedIn](https://www.linkedin.com/in/{{ site.linkedin_username }}/)
- [GitHub](https://github.com/{{ site.github_username }})
- [NPS OR roster](https://nps.edu/web/or/roster)
- [Substack]({{ site.substack_url }})
