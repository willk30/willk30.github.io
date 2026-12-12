---
layout: page
title: Writing
permalink: /writing/
description: My articles for Army Sustainment, interviews and coverage of my research.
nav: true
nav_order: 4
---

<section class="spread">
  <h2>Army Sustainment</h2>
  <div>
    {% bibliography --query @*[keywords=trade] --template article %}
  </div>
</section>
<section class="spread" id="press-and-coverage">
  <h2>Interviews and press</h2>
  <ul>
    {% for m in site.data.writing.media %}
      <li class="story">
        <p class="entry-meta">{{ m.outlet }} · {{ m.date | date: "%B %Y" }}</p>
        <a class="story-title" href="{{ m.url }}">{{ m.title }} {% include icons.liquid name="out" %}</a>
      </li>
    {% endfor %}
  </ul>
</section>
<p class="afterword">I also write <a href="{{ site.substack_url }}">Will's AI Field Notes</a> on Substack.</p>
