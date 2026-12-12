---
layout: page
title: Research
permalink: /research/
description: How I model cargo access, grouping and balance, and what I'm testing with GPUs and language models.
nav: true
nav_order: 1
---

<section id="packing" class="spread">
  <h2>Packing for access</h2>
  <div>
    <p>When I commanded an Army company, I wanted my soldiers to be able to reach the equipment they needed first. That gets tricky when several items have to stay together.</p>
    <p>In the <a href="{{ '/' | relative_url }}#packing-example">six-item example</a>, try switching between layouts. When we account for distance to the door alone, boxes 5 and 6 sit at opposite ends. When we also reward keeping them close, they sit side by side.</p>
    <p>Our method rearranges a few items at a time. We tested it against 14 other methods with the same time limit per case. It matched the best score in 76 of 90 cases.</p>
    {% include paper-links.liquid key="kirschenman2026nrl" %}
  </div>
</section>
<section class="spread">
  <h2>Balancing a load</h2>
  <div>
    <p>Moving heavy cargo closer to a ramp can put too much weight on one side of a ship.</p>
    <p>In our single-ship tests, we got the best overall results by planning for access and grouping first. If the load was out of balance, we adjusted a subset of the cargo. The process took a few minutes on average.</p>
    {% include paper-links.liquid key="kirschenman2026omega" %}
  </div>
</section>
<section class="spread">
  <h2>Planning across ships</h2>
  <div>
    <p>Which cargo goes on which ship, and when should each ship arrive? In my dissertation, I used a genetic algorithm to search for good schedules. I estimated what would fit on each ship so I could compare schedules without building a full layout for each one.</p>
    {% include paper-links.liquid key="kirschenman2026dissertation" %}
  </div>
</section>
<section class="spread">
  <h2>Work in progress</h2>
  <div>
    <h3>Optimization on GPUs</h3>
    <p>I test NVIDIA cuOpt on the Hamming and GB300 systems at the Naval Postgraduate School. I want to know which optimization problems run faster on a GPU and how much time the switch saves.</p>
    <h3>Language models that get stuck</h3>
    <p>Some small language models repeat the same reasoning until they run out of room to answer. I run models locally and test whether changing a few weights can break that loop without hurting answers they already get right.</p>
  </div>
</section>
