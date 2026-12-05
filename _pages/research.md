---
layout: page
title: Research
permalink: /research/
description: Spatial optimization, GPU-accelerated solvers, and weight-space analysis for open-weight models.
nav: true
nav_order: 1
---

Standard packing models only check whether every item fits inside a container. My work models what comes off first, which items stay together, and whether the deck stays balanced. That problem started in combat load planning and carries over to warehouse waves, humanitarian staging, and container shipping.

## Dissertation work

My dissertation at NC State built three linked models and solution methods across single-deck, balanced-deck, and fleet-level planning.

<section class="topic-block">
  <h3>Prioritized 2-D packing</h3>
  <p>
    Places high-priority cargo near the access gate and keeps related items together using a priority matrix inside 2-D orthogonal packing. Direct mixed-integer solvers bog down on realistic instances, so I solve a sliding window of small subproblems over priority-ordered subsets alongside tight lower bounds. The method beats commercial solvers and standard heuristics on both speed and layout quality.
  </p>
  <p class="inline-links">
    <a href="https://doi.org/10.1002/nav.70087">Naval Research Logistics, 2026</a>
    <a href="https://doi.org/10.31224/4647">Preprint</a>
    <a href="https://doi.org/10.5061/dryad.8pk0p2p1z">Data and code</a>
  </p>
</section>

<section class="topic-block">
  <h3>Combat loading with balance</h3>
  <p>
    Extends priority-aware packing to ship decks with fixed cargo lists, deck obstacles, separation rules, and a hard center-of-gravity limit. Comparing a full mixed-integer formulation against the sliding-window matheuristic and a balance penalty with a fast repair step gives planners workable deck layouts in minutes without breaking priority order.
  </p>
  <p class="inline-links">
    <a href="https://doi.org/10.1016/j.omega.2026.103638">Omega, 2026</a>
    <a href="https://doi.org/10.31224/6041">Preprint</a>
    <a href="https://doi.org/10.5061/dryad.vt4b8gv5z">Data and code</a>
    <a href="https://news.ncsu.edu/2026/08/cracking-the-packing-code-new-models-incorporate-item-priority-location-and-weight-distribution/">NC State News</a>
    <a href="https://www.eurekalert.org/news-releases/1141737">EurekAlert!</a>
    <a href="/writing/#press-and-coverage">More coverage</a>
  </p>
</section>

<section class="topic-block">
  <h3>Multi-vessel selection and waves</h3>
  <p>
    Moves from a single deck to an amphibious force by choosing which unit groups ride which vessels and which ships land in each wave. Exact decomposition stalls on nested packing subproblems, so I pair a genetic algorithm with a fast packing bound as a proxy and a wave-based crossover operator. Ramp congestion drives fleet choices, and no single ship class wins every wave.
  </p>
  <p class="inline-links">
    <a href="/publications/">Dissertation, 2026</a>
  </p>
</section>

## GPU optimization and local AI

Alongside spatial optimization, I work on running large-scale solvers and open-weight models on campus GPU systems and local workstations.

<section class="topic-block">
  <h3>GPU-accelerated optimization on NPS clusters</h3>
  <p>
    Setting up reproducible solver runs, containers, and benchmark suites with NVIDIA cuOpt on NPS's Hamming cluster and DGX GB300 servers. The goal is to give faculty and thesis students a practical way to run large linear, mixed-integer, and vehicle-routing models on campus GPUs.
  </p>
</section>

<section class="topic-block">
  <h3>Weight-space analysis and open-weight models</h3>
  <p>
    Testing gradient-free, tensor-level weight edits to diagnose and fix specific failure modes in open-weight language models without retraining, such as rescuing reasoning loops on math benchmarks. In parallel, I benchmark and run local models on Apple Silicon (MLX) and multi-GPU NVIDIA GB300 servers to see what holds up offline.
  </p>
</section>

## Methods and tools

When exact evaluation gets too slow, I break big problems into smaller pieces and test fast bounds and proxy scores in controlled experiments. My optimization code runs in Julia with JuMP and Gurobi, alongside Python, PyTorch, MLX, and NVIDIA cuOpt on NPS's Hamming HPC cluster and DGX GB300 systems.

## Current directions

- **Nested packing:** Loading items into modules and modules into transports while preserving readiness across levels.
- **Planner-ready tooling:** Turning packing and routing models into software operational planners can run directly.
- **Thesis advising:** Advising NPS master's students on airborne load allocation, unmanned maritime logistics siting, naval aviation endurance supply, and military healthcare capacity.

## Earlier work

Before my Ph.D., I led development of VADR, an R Shiny visualization and data-collection app for Army Futures Command wargames. That work ran at MORS and won Best Presentation in the Wargaming Working Group at AORS in 2021.
