---
layout: page
title: Research
permalink: /research/
description: Spatial optimization, GPU-accelerated solvers, and weight-space analysis for open-weight models.
nav: true
nav_order: 1
---

Most packing models only check whether every item fits inside a container. My work models what has to come off first, which items belong together, and whether the loaded deck stays balanced. That structure grew out of combat load planning and carries directly into warehouse waves, humanitarian staging, and container operations.

## Dissertation work

My dissertation at NC State developed three linked models and solution methods across single-deck, balanced-deck, and fleet-level planning.

<section class="topic-block">
  <h3>Prioritized 2-D packing</h3>
  <p>
    Embeds a priority matrix into 2-D orthogonal packing so high-priority cargo sits near the access gate and related items stay grouped together. Because full mixed-integer formulations bog down quickly, I solve a sliding window of small subproblems over priority-ordered subsets and pair them with tight lower bounds. The approach beats direct solvers and standard heuristic baselines on both speed and layout quality.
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
    Applies priority-aware packing to ship decks with fixed cargo lists, deck obstacles, separation rules, and a hard center-of-gravity constraint. Comparing a full mixed-integer formulation, the sliding-window matheuristic, and a balance penalty paired with a fast repair step produces workable deck plans in minutes without breaking priority order.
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
    Scales from one deck to an amphibious landing force: choosing which unit groups ride which vessels, and which ships land in each wave. Exact decomposition repeatedly stalls on nested packing subproblems, so I pair a genetic algorithm with a fast packing bound as a proxy and a crossover operator built around wave structure. Across realistic scenarios, ramp congestion drives fleet selection, and no single ship class dominates every wave.
  </p>
  <p class="inline-links">
    <a href="/publications/">Dissertation, 2026</a>
  </p>
</section>

## GPU optimization and local AI

Alongside spatial optimization, my recent work focuses on bringing large-scale solvers and open-weight AI models onto university GPU hardware and local workstations.

<section class="topic-block">
  <h3>GPU-accelerated optimization on NPS clusters</h3>
  <p>
    Building reproducible solver workflows, container setups, and benchmark suites with NVIDIA cuOpt across NPS's Hamming cluster and DGX GB300 systems. The goal is to give faculty and thesis students practical paths for running large linear, mixed-integer, and vehicle-routing models on campus GPUs.
  </p>
</section>

<section class="topic-block">
  <h3>Weight-space analysis and open-weight models</h3>
  <p>
    Studying gradient-free, tensor-level weight edits to diagnose and repair specific failure modes in open-weight language models without retraining, such as rescuing reasoning loops on math benchmarks. In parallel, I test and serve local models across Apple Silicon (MLX) and multi-GPU NVIDIA GB300 servers to understand what runs reliably offline.
  </p>
</section>

## Methods and tools

I focus on making search cheap when exact evaluation is expensive: breaking large models into tractable pieces, building fast lower bounds and proxy scores, and running controlled computational experiments. My optimization code runs in **Julia** with **JuMP** and **Gurobi**, alongside **Python**, **PyTorch**, **MLX**, and **NVIDIA cuOpt** on NPS's **Hamming** HPC cluster and **DGX GB300** systems.

## Current directions

- **Nested packing:** Loading items into modules and modules into transports while preserving readiness across levels.
- **Planner-ready tooling:** Translating packing and routing models into software that operational planners can run directly.
- **Thesis advising:** Mentoring NPS master's students on airborne load allocation, unmanned maritime logistics siting, naval aviation endurance supply, and military healthcare capacity.

## Earlier work

Before my Ph.D., I led development of VADR, a cloud visualization and data-collection application built in R Shiny for large-scale Army Futures Command wargames. That work was presented at MORS and won Best Presentation in the Wargaming Working Group at AORS in 2021.
