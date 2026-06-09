from pathlib import Path

import streamlit as st


ROOT = Path(__file__).parent
IMAGES = ROOT / "assets" / "images"
PAPER = ROOT / "assets" / "paper" / "PFEM.pdf"

st.set_page_config(
    page_title="PFEM | Pretrain Finite Element Method",
    page_icon=str(ROOT / "favicon.ico"),
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_data
def load_paper() -> bytes:
    return PAPER.read_bytes()


def image(name: str) -> str:
    return str(IMAGES / name)


st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --pfem-ink: #f4f7fb;
    --pfem-navy: #07101d;
    --pfem-soft: #0d1a2a;
    --pfem-paper: #07101d;
    --pfem-panel: #0c1929;
    --pfem-muted: #aab6c5;
    --pfem-orange: #ff5b24;
    --pfem-cyan: #74d8df;
}

html { scroll-behavior: smooth; }

.stApp {
    background:
      linear-gradient(rgba(116,216,223,.06) 1px, transparent 1px),
      linear-gradient(90deg, rgba(116,216,223,.06) 1px, transparent 1px),
      radial-gradient(circle at 82% 10%, rgba(116,216,223,.16), transparent 24%),
      radial-gradient(circle at 32% 22%, rgba(255,91,36,.11), transparent 24%),
      var(--pfem-navy);
    background-size: 64px 64px, 64px 64px, auto, auto, auto;
    color: var(--pfem-ink);
    font-family: "DM Sans", sans-serif;
    font-size: 17px;
}

[data-testid="stHeader"] { display: none; }
[data-testid="stMainBlockContainer"] {
    max-width: 1240px;
    padding: 0 2rem 5rem;
}

.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.pfem-brand, .pfem-button {
    color: var(--pfem-ink);
    font-family: "Manrope", sans-serif !important;
}

.stApp p, .stApp li {
    font-size: 1.06rem;
}

a {
    color: var(--pfem-cyan);
    text-decoration: none !important;
}

.pfem-nav {
    position: sticky;
    z-index: 999;
    top: 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 0 -2rem;
    padding: 1rem 2rem;
    color: white;
    border-bottom: 1px solid rgba(255,255,255,.12);
    background: rgba(7,16,29,.94);
    backdrop-filter: blur(16px);
}

.pfem-brand {
    display: flex;
    align-items: center;
    gap: .75rem;
    color: white !important;
    font-size: 1.25rem;
    font-weight: 800;
    letter-spacing: .08em;
}

.pfem-logo {
    position: relative;
    width: 28px;
    height: 28px;
    transform: rotate(30deg);
}

.pfem-logo i {
    position: absolute;
    width: 16px;
    height: 16px;
    border: 1.5px solid var(--pfem-orange);
}

.pfem-logo i:nth-child(2) {
    top: 6px;
    left: 6px;
    border-color: var(--pfem-cyan);
}

.pfem-logo i:nth-child(3) {
    right: 0;
    bottom: 0;
    border-color: rgba(255,255,255,.62);
}

.pfem-links {
    display: flex;
    gap: 1.8rem;
    align-items: center;
}

.pfem-links a {
    color: rgba(255,255,255,.76) !important;
    font-size: 1rem;
    font-weight: 700;
}

.pfem-links a:last-child {
    padding: .55rem .9rem;
    color: white !important;
    border: 1px solid rgba(255,255,255,.25);
}

.pfem-hero-bg {
    display: none;
}

.pfem-hero-copy { padding: 7.5rem 0 4rem; }

.pfem-eyebrow, .pfem-kicker {
    margin-bottom: 1.5rem;
    color: var(--pfem-orange);
    font-size: .95rem;
    font-weight: 800;
    letter-spacing: .13em;
    text-transform: uppercase;
}

.pfem-eyebrow { color: var(--pfem-cyan); }

.pfem-hero-title {
    margin: 0 0 1.7rem;
    color: white !important;
    font-family: "Manrope", sans-serif;
    font-size: clamp(3.4rem, 6vw, 5.5rem);
    font-weight: 700;
    letter-spacing: -.065em;
    line-height: .98;
}

.pfem-hero-title span { color: var(--pfem-orange); }

.pfem-lead {
    max-width: 650px;
    color: rgba(255,255,255,.76);
    font-size: 1.18rem;
    line-height: 1.75;
}

.pfem-hero-figure {
    margin-top: 7.4rem;
    padding: .8rem;
    background: var(--pfem-panel);
    box-shadow: 0 35px 90px rgba(0,0,0,.35);
    transform: rotate(1deg);
}

.pfem-stat {
    padding: 1.1rem 0;
    color: white;
    border-top: 1px solid rgba(255,255,255,.14);
}

.pfem-stat strong { display: block; font-size: 1rem; }
.pfem-stat span { color: rgba(255,255,255,.62); font-size: 1rem; }

.pfem-section {
    padding: 6.5rem 0 2rem;
}

.pfem-section-title {
    margin: 0 0 1.4rem;
    color: var(--pfem-ink) !important;
    font-family: "Manrope", sans-serif;
    font-size: clamp(2.4rem, 5vw, 4rem);
    font-weight: 700;
    letter-spacing: -.055em;
    line-height: 1.08;
}

.pfem-section-title span { color: #9ba8b8; font-weight: 500; }

.pfem-section-lead {
    max-width: 780px;
    color: var(--pfem-muted);
    font-size: 1.16rem;
    line-height: 1.8;
}

.pfem-method-card {
    min-height: 330px;
    padding: 1.8rem;
    border-top: 1px solid rgba(255,255,255,.14);
    border-bottom: 1px solid rgba(255,255,255,.14);
    background: rgba(12,25,41,.82);
}

.pfem-method-card .num {
    display: block;
    margin-bottom: 3rem;
    color: var(--pfem-orange);
    font-size: .95rem;
    font-weight: 800;
}

.pfem-method-card .icon {
    display: grid;
    width: 54px;
    height: 54px;
    margin-bottom: 1.6rem;
    place-items: center;
    color: white;
    color: var(--pfem-navy);
    background: var(--pfem-cyan);
    font-family: "Manrope", sans-serif;
    font-weight: 800;
}

.pfem-method-card h3 {
    margin-bottom: .8rem;
    color: var(--pfem-ink);
    font-size: 1.4rem;
}

.pfem-method-card p { color: var(--pfem-muted); font-size: 1.08rem; }

.pfem-dark-band {
    margin: 6rem -2rem 0;
    padding: 5rem 2rem;
    color: white;
    background: var(--pfem-navy);
}

.pfem-dark-band .pfem-section-title { color: white; }
.pfem-dark-band .pfem-section-lead { color: rgba(255,255,255,.55); }

.st-key-benchmarks_band {
    margin: 6rem -2rem 0;
    padding: 5rem 2rem;
    color: white;
    background: var(--pfem-navy);
}
.st-key-benchmarks_band .pfem-section-title { color: white; }
.st-key-benchmarks_band .pfem-section-lead { color: rgba(255,255,255,.55); }

[data-testid="stVerticalBlockBorderWrapper"] {
    overflow: hidden;
    border-color: rgba(255,255,255,.14) !important;
    border-radius: 0 !important;
    background: var(--pfem-panel);
    box-shadow: none;
}

.pfem-card-copy { padding: .4rem .15rem .8rem; }
.pfem-card-tag {
    color: var(--pfem-orange);
    font-size: .95rem;
    font-weight: 800;
    letter-spacing: .12em;
    text-transform: uppercase;
}
.pfem-card-copy h3 { margin: .7rem 0 .5rem; color: white; font-size: 1.6rem; }
.pfem-card-copy p { color: var(--pfem-muted); font-size: 1.08rem; }

.stTabs [data-baseweb="tab-list"] {
    gap: .35rem;
    overflow-x: auto;
}

.stTabs [data-baseweb="tab"] {
    height: auto;
    padding: .65rem 1rem;
    color: var(--pfem-muted);
    border-radius: 999px;
    background: transparent;
    font-size: 1rem;
    font-weight: 700;
}

.stTabs [aria-selected="true"] {
    color: white !important;
    background: var(--pfem-orange) !important;
}

.stTabs [data-baseweb="tab-highlight"] { display: none; }
.stTabs [data-baseweb="tab-border"] { display: none; }

.pfem-result-copy {
    min-height: 230px;
    padding: 1.8rem;
    color: white;
    background: var(--pfem-panel);
}
.pfem-result-copy span { color: var(--pfem-orange); font-size: 1rem; font-weight: 800; }
.pfem-result-copy h3 { margin: 2.5rem 0 .8rem; color: white; font-size: 1.5rem; }
.pfem-result-copy p { color: rgba(255,255,255,.72); font-size: 1.08rem; }

.pfem-paper {
    padding: 2.4rem;
    background: var(--pfem-panel);
    border-left: 12px solid var(--pfem-orange);
    box-shadow: 0 24px 70px rgba(0,0,0,.28);
}
.pfem-paper h2 {
    color: var(--pfem-ink);
    font-size: clamp(1.8rem, 4vw, 3rem);
    letter-spacing: -.04em;
    line-height: 1.2;
}
.pfem-paper .authors { color: #c2ccd8; font-size: 1.08rem; }
.pfem-paper .authors strong { color: var(--pfem-orange); }
.pfem-paper .venue { color: var(--pfem-muted); font-size: 1.08rem; }

.pfem-terminal {
    overflow: hidden;
    color: #d6e0e9;
    border: 1px solid rgba(255,255,255,.12);
    background: #0c1929;
}
.pfem-terminal-head {
    padding: .7rem 1rem;
    color: rgba(255,255,255,.62);
    border-bottom: 1px solid rgba(255,255,255,.09);
    font-size: 1rem;
}
.pfem-terminal pre {
    margin: 0;
    padding: 1.5rem;
    overflow-x: auto;
    font-size: 1.04rem;
    line-height: 1.9;
}
.pfem-terminal .prompt { color: var(--pfem-orange); }
.pfem-terminal .comment { color: #91a0b2; }

.pfem-footer {
    margin: 6rem -2rem -5rem;
    padding: 3rem 2rem;
    color: rgba(255,255,255,.72);
    background: #050b13;
    font-size: 1rem;
}
.pfem-footer a { color: white !important; margin-right: 1.2rem; }

[data-testid="stCaptionContainer"],
[data-testid="stImageCaption"] {
    color: var(--pfem-muted) !important;
    font-size: 1rem !important;
}

[data-testid="stCode"] {
    border: 1px solid rgba(255,255,255,.12);
}

[data-testid="stCode"] code {
    font-size: 1rem !important;
}

.stLinkButton a, .stDownloadButton button {
    min-height: 3rem;
    border: 0 !important;
    border-radius: 0 !important;
    color: white !important;
    background: var(--pfem-orange) !important;
    font-family: "Manrope", sans-serif;
    font-weight: 700;
}
.stLinkButton a:hover, .stDownloadButton button:hover {
    background: #ff7448 !important;
}

@media (max-width: 800px) {
    [data-testid="stMainBlockContainer"] { padding-inline: 1rem; }
    .pfem-nav { margin-inline: -1rem; padding-inline: 1rem; }
    .pfem-links a:not(:last-child) { display: none; }
    .pfem-hero-copy { padding-top: 5rem; }
    .pfem-hero-title { font-size: clamp(2.8rem, 14vw, 4.2rem); }
    .pfem-hero-figure { margin-top: 1rem; transform: none; }
    .pfem-dark-band, .st-key-benchmarks_band, .pfem-footer { margin-inline: -1rem; padding-inline: 1rem; }
    .pfem-method-card { min-height: 0; }
    .stApp { font-size: 16px; }
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="pfem-hero-bg"></div>', unsafe_allow_html=True)
st.markdown(
    """
<nav class="pfem-nav">
  <a class="pfem-brand" href="#top">
    <span class="pfem-logo"><i></i><i></i><i></i></span> PFEM
  </a>
  <div class="pfem-links">
    <a href="#method">Method</a>
    <a href="#benchmarks">Benchmarks</a>
    <a href="#results">Results</a>
    <a href="#publication">Publication</a>
    <a href="https://github.com/yizheng-wang/PFEM" target="_blank">Code ↗</a>
  </div>
</nav>
<span id="top"></span>
""",
    unsafe_allow_html=True,
)

hero_copy, hero_figure = st.columns([0.92, 1.08], gap="large", vertical_alignment="center")
with hero_copy:
    st.markdown(
        """
<div class="pfem-hero-copy">
  <div class="pfem-eyebrow">Journal of the Mechanics and Physics of Solids, 2026</div>
  <h1 class="pfem-hero-title">Pretrain<br><span>Finite Element</span><br>Method</h1>
  <p class="pfem-lead">
    A physics-driven framework that bridges the speed of neural operators
    with the accuracy and robustness of classical finite element methods.
  </p>
</div>
""",
        unsafe_allow_html=True,
    )
    action_a, action_b = st.columns(2)
    with action_a:
        st.download_button(
            "Read the paper ↓",
            data=load_paper(),
            file_name="PFEM.pdf",
            mime="application/pdf",
            width="stretch",
        )
    with action_b:
        st.link_button(
            "View on GitHub ↗",
            "https://github.com/yizheng-wang/PFEM",
            width="stretch",
        )

    stat_a, stat_b, stat_c = st.columns(3)
    stats = [
        ("Label-free", "physics pretraining"),
        ("Mesh-aware", "explicit differentiation"),
        ("Solver-ready", "FEM warm starts"),
    ]
    for col, (title, detail) in zip((stat_a, stat_b, stat_c), stats):
        with col:
            st.markdown(
                f'<div class="pfem-stat"><strong>{title}</strong><span>{detail}</span></div>',
                unsafe_allow_html=True,
            )

with hero_figure:
    st.image(image("pfem-method.png"), width="stretch")

st.markdown(
    """
<section class="pfem-section">
  <div class="pfem-kicker">The idea</div>
  <h2 class="pfem-section-title">Do not replace the solver.<br><span>Give it a better place to start.</span></h2>
  <p class="pfem-section-lead">
    PFEM learns a parametric solution operator from governing physics, without
    requiring labeled finite element solutions. Its prediction then initializes
    a conventional numerical solver, preserving solver-level accuracy while
    reducing iterative effort.
  </p>
</section>
<span id="method"></span>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<section class="pfem-section">
  <div class="pfem-kicker">Method</div>
  <h2 class="pfem-section-title">Physics first.<br>Precision follows.</h2>
  <p class="pfem-section-lead">
    The framework couples an irregular-mesh Transolver with finite element
    shape functions, then hands the learned field to a trusted solver.
  </p>
</section>
""",
    unsafe_allow_html=True,
)

method_cols = st.columns(3, gap="small")
method_cards = [
    (
        "01",
        "X",
        "Encode the problem",
        "Coordinates, irregular geometry, material parameters and boundary conditions are represented together on the computational mesh.",
    ),
    (
        "02",
        "φ",
        "Pretrain with physics",
        "Finite element shape functions provide explicit spatial derivatives for physics-informed optimization without labeled displacement fields.",
    ),
    (
        "03",
        "→",
        "Warm-start the solver",
        "The neural prediction supplies a strong initial field to FEM or Newton iterations, which recover the final high-accuracy solution.",
    ),
]
for col, (number, symbol, title, copy) in zip(method_cols, method_cards):
    with col:
        st.markdown(
            f"""
<article class="pfem-method-card">
  <span class="num">{number}</span>
  <div class="icon">{symbol}</div>
  <h3>{title}</h3>
  <p>{copy}</p>
</article>
""",
            unsafe_allow_html=True,
        )

st.markdown("#### Mesh-native differentiation")
st.image(
    image("computational-graph.png"),
    caption="Explicit differentiation connects neural operator outputs directly to finite element kinematics and physics losses.",
    width="stretch",
)

st.markdown('<span id="benchmarks"></span>', unsafe_allow_html=True)
with st.container(key="benchmarks_band"):
    st.markdown(
        """
<div class="pfem-kicker">Benchmarks</div>
<h2 class="pfem-section-title">One framework.<br>Many mechanics.</h2>
<p class="pfem-section-lead">
  PFEM is evaluated across changing geometries, materials, loads,
  nonlinear constitutive behavior and complex three-dimensional topology.
</p>
""",
        unsafe_allow_html=True,
    )

    bench_a, bench_b, bench_c = st.columns(3, gap="medium")
    benchmarks = [
        (
            bench_a,
            "elasticity-benchmark.png",
            "2D linear elasticity",
            "Random perforated plates",
            "Generalization across geometry, spatially varying material properties and random boundary loads.",
        ),
        (
            bench_b,
            "hyperelasticity-benchmarks.png",
            "Nonlinear mechanics",
            "Hyperelasticity",
            "Warm starts for nonlinear beams and Cook membrane problems solved with Newton iterations.",
        ),
        (
            bench_c,
            "tpms-solid.png",
            "Complex topology",
            "TPMS structures",
            "Operator learning on unstructured point clouds for 3D solid and sheet structures across topology families.",
        ),
    ]
    for col, filename, tag, title, copy in benchmarks:
        with col:
            with st.container(border=True):
                st.image(image(filename), width="stretch")
                st.markdown(
                    f"""
<div class="pfem-card-copy">
  <span class="pfem-card-tag">{tag}</span>
  <h3>{title}</h3>
  <p>{copy}</p>
</div>
""",
                    unsafe_allow_html=True,
                )

st.markdown(
    """
<span id="results"></span>
<section class="pfem-section">
  <div class="pfem-kicker">Results</div>
  <h2 class="pfem-section-title">From prediction<br>to convergence.</h2>
  <p class="pfem-section-lead">
    Explore representative displacement predictions, error fields and
    warm-start behavior from the paper.
  </p>
</section>
""",
    unsafe_allow_html=True,
)

tabs = st.tabs(["Elasticity", "Cook membrane", "3D solid", "3D sheet"])
results = [
    (
        "elasticity-results.png",
        "01 / 04",
        "Geometry, material and load",
        "PFEM predicts the displacement field under simultaneous changes in holes, material distribution and boundary loading, then accelerates the finite element solve.",
    ),
    (
        "cook-results.png",
        "02 / 04",
        "Nonlinear Cook membrane",
        "A physics-informed neural prediction supplies the initial displacement field for Newton iterations while the classical solver retains final solution accuracy.",
    ),
    (
        "tpms-solid.png",
        "03 / 04",
        "Three-dimensional solids",
        "PFEM learns displacement operators across complex TPMS solid topologies represented as unstructured three-dimensional point clouds.",
    ),
    (
        "tpms-sheet.png",
        "04 / 04",
        "Three-dimensional sheets",
        "The point-cloud operator transfers across families of thin TPMS structures while preserving low displacement prediction error.",
    ),
]
for tab, (filename, count, title, copy) in zip(tabs, results):
    with tab:
        result_image, result_copy = st.columns([3, 1], gap="small", vertical_alignment="top")
        with result_image:
            st.image(image(filename), width="stretch")
        with result_copy:
            st.markdown(
                f"""
<div class="pfem-result-copy">
  <span>{count}</span>
  <h3>{title}</h3>
  <p>{copy}</p>
</div>
""",
                unsafe_allow_html=True,
            )

st.markdown(
    """
<span id="publication"></span>
<section class="pfem-section">
  <div class="pfem-paper">
    <div class="pfem-kicker">Publication · JMPS 2026</div>
    <h2>Pretrain finite element method: A pretraining and warm-start framework for PDEs via physics-informed neural operators</h2>
    <p class="authors"><strong>Yizheng Wang</strong>, Zhongkai Hao, Mohammad Sadegh Eshaghi, Cosmin Anitescu, Xiaoying Zhuang, Timon Rabczuk, Yinghua Liu</p>
    <p class="venue"><em>Journal of the Mechanics and Physics of Solids</em>, Volume 214, 106682.</p>
    <p>
      <a href="https://doi.org/10.1016/j.jmps.2026.106682" target="_blank">DOI ↗</a>
      &nbsp;&nbsp;·&nbsp;&nbsp;
      <a href="https://www.sciencedirect.com/science/article/abs/pii/S0022509626001833" target="_blank">ScienceDirect ↗</a>
      &nbsp;&nbsp;·&nbsp;&nbsp;
      <a href="https://arxiv.org/abs/2601.03086" target="_blank">arXiv ↗</a>
    </p>
  </div>
</section>
""",
    unsafe_allow_html=True,
)

st.markdown("#### BibTeX")
st.code(
    """@article{wang2026pfem,
  title   = {Pretrain finite element method: A pretraining and warm-start framework for PDEs via physics-informed neural operators},
  author  = {Wang, Yizheng and Hao, Zhongkai and Eshaghi, Mohammad Sadegh and Anitescu, Cosmin and Zhuang, Xiaoying and Rabczuk, Timon and Liu, Yinghua},
  journal = {Journal of the Mechanics and Physics of Solids},
  volume  = {214},
  pages   = {106682},
  year    = {2026},
  doi     = {10.1016/j.jmps.2026.106682}
}""",
    language="bibtex",
)

st.markdown(
    """
<section class="pfem-section">
  <div class="pfem-kicker">Get started</div>
  <h2 class="pfem-section-title">Run PFEM on your own mechanics problems.</h2>
  <p class="pfem-section-lead">
    The repository includes Transolver and FNO models, data generation utilities,
    training scripts and visualization workflows.
  </p>
</section>
""",
    unsafe_allow_html=True,
)

start_copy, start_code = st.columns([0.8, 1.2], gap="large", vertical_alignment="center")
with start_copy:
    st.link_button(
        "Explore the repository ↗",
        "https://github.com/yizheng-wang/PFEM",
        width="stretch",
    )
    st.link_button(
        "Download datasets ↗",
        "https://cloud.tsinghua.edu.cn/d/8563cdebd4754aa58fe8/",
        width="stretch",
    )

with start_code:
    st.markdown(
        """
<div class="pfem-terminal">
  <div class="pfem-terminal-head">terminal</div>
  <pre><span class="comment"># Clone and enter the project</span>
<span class="prompt">$</span> git clone https://github.com/yizheng-wang/PFEM.git
<span class="prompt">$</span> cd PFEM

<span class="comment"># Create the environment</span>
<span class="prompt">$</span> conda create -n pfem python=3.11
<span class="prompt">$</span> conda activate pfem

<span class="comment"># Run a small elasticity experiment</span>
<span class="prompt">$</span> python -m Elasticty_holes.geo.exp_elas_PINO_transolver \
  --ntrain 10 --ntest 2 --epochs 5</pre>
</div>
""",
        unsafe_allow_html=True,
    )

st.markdown(
    """
<footer class="pfem-footer">
  <strong>PFEM</strong> · Physics-informed pretraining for finite element computation.
  <br><br>
  <a href="https://github.com/yizheng-wang/PFEM" target="_blank">GitHub</a>
  <a href="https://yizheng-wang.github.io/" target="_blank">Homepage</a>
  <a href="https://scholar.google.com/citations?user=E93OT2EAAAAJ&hl=en&oi=ao" target="_blank">Google Scholar</a>
  <a href="mailto:wang-yz19@tsinghua.edu.cn">wang-yz19@tsinghua.edu.cn</a>
</footer>
""",
    unsafe_allow_html=True,
)
