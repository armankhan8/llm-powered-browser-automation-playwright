import gradio as gr

from src.ui_folder.main import WebuiManager
from src.ui_folder.components.agent_settings_tab import create_agent_settings_tab
from src.ui_folder.components.browser_settings_tab import create_browser_settings_tab
from src.ui_folder.components.browser_use_agent_tab import create_browser_use_agent_tab


theme_map = {
    "Default": gr.themes.Default(),
    "Soft": gr.themes.Soft(),
    "Monochrome": gr.themes.Monochrome(),
    "Glass": gr.themes.Glass(),
    "Origin": gr.themes.Origin(),
    "Citrus": gr.themes.Citrus(),
    "Ocean": gr.themes.Ocean(),
    "Base": gr.themes.Base()
}


def create_ui(theme_name="Ocean"):
    css = """
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,650&family=Spline+Sans:wght@400;500;600&display=swap');

    :root{
      --bg0: #070A11;
      --bg1: #0B1020;
      --card: rgba(255,255,255,0.06);
      --card2: rgba(255,255,255,0.08);
      --stroke: rgba(255,255,255,0.10);
      --text: rgba(255,255,255,0.92);
      --muted: rgba(255,255,255,0.70);
      --muted2: rgba(255,255,255,0.55);
      --brand: #7C5CFF;
      --brand2:#2FE8A7;
      --warn: #FFB020;
      --danger: #FF4D6D;
      --radius: 18px;
      --shadow: 0 18px 55px rgba(0,0,0,0.55);
    }

    /* Page background + overall typography */
    body, .gradio-container {
      background: radial-gradient(1200px 600px at 15% -10%, rgba(124,92,255,0.35), transparent 55%),
                  radial-gradient(900px 520px at 110% 15%, rgba(47,232,167,0.18), transparent 55%),
                  linear-gradient(180deg, var(--bg0), var(--bg1)) !important;
      color: var(--text) !important;
      font-family: "Spline Sans", ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif !important;
    }

    /* Main container sizing */
    .gradio-container {
      width: min(1180px, 92vw) !important;
      margin: 22px auto 30px auto !important;
      padding: 0 !important;
    }

    /* Subtle top glow separator */
    .app-shell {
      border: 1px solid var(--stroke);
      background: linear-gradient(180deg, rgba(255,255,255,0.06), rgba(255,255,255,0.03));
      border-radius: calc(var(--radius) + 6px);
      box-shadow: var(--shadow);
      overflow: hidden;
    }

    /* Header */
    .hero {
      padding: 20px 22px 16px 22px;
      background:
        radial-gradient(900px 300px at 25% 0%, rgba(124,92,255,0.22), transparent 60%),
        radial-gradient(800px 260px at 90% 40%, rgba(47,232,167,0.12), transparent 60%),
        rgba(0,0,0,0.12);
      border-bottom: 1px solid var(--stroke);
    }
    .hero-title {
      font-family: "Fraunces", ui-serif, Georgia, serif;
      font-size: 28px;
      line-height: 1.1;
      letter-spacing: -0.02em;
      margin: 0;
      color: var(--text);
    }
    .hero-subtitle {
      margin-top: 8px;
      margin-bottom: 0;
      color: var(--muted);
      font-size: 13.5px;
    }
    .hero-badges {
      margin-top: 12px;
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      align-items: center;
    }
    .badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 7px 10px;
      border-radius: 999px;
      border: 1px solid var(--stroke);
      background: rgba(255,255,255,0.06);
      color: var(--muted);
      font-size: 12px;
    }
    .badge-dot {
      width: 8px;
      height: 8px;
      border-radius: 999px;
      background: linear-gradient(135deg, var(--brand), var(--brand2));
      box-shadow: 0 0 0 3px rgba(124,92,255,0.16);
    }

    /* Tabs */
    .gradio-container .tabs {
      padding: 14px 16px 18px 16px;
    }
    .gradio-container .tabitem {
      border-radius: var(--radius);
    }
    button, .gr-button {
      border-radius: 12px !important;
    }

    /* Card-ish blocks */
    .panel {
      border: 1px solid var(--stroke);
      background: rgba(255,255,255,0.05);
      border-radius: var(--radius);
      padding: 14px;
    }
    .panel-title {
      font-size: 12px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--muted2);
      margin: 2px 0 10px 0;
    }

    /* Chat polish */
    #browser_use_chatbot {
      border: 1px solid var(--stroke);
      border-radius: var(--radius);
      background: rgba(0,0,0,0.18);
    }

    /* Inputs */
    textarea, input, .wrap, .gr-text-input, .gr-number {
      border-radius: 12px !important;
    }

    /* Small responsive tweaks */
    @media (max-width: 920px){
      .gradio-container { width: min(980px, 94vw) !important; }
      .hero-title { font-size: 24px; }
    }
    """

    # dark mode in default
    js_func = """
    function refresh() {
        const url = new URL(window.location);

        if (url.searchParams.get('__theme') !== 'dark') {
            url.searchParams.set('__theme', 'dark');
            window.location.href = url.href;
        }
    }
    """

    ui_manager = WebuiManager()

    with gr.Blocks(
            title="Browser Use WebUI", theme=theme_map[theme_name], css=css, js=js_func,
    ) as demo:
        with gr.Column(elem_classes=["app-shell"]):
            gr.HTML(
                """
                <div class="hero">
                  <h1 class="hero-title">Agents with Playwright</h1>
                  <p class="hero-subtitle">
                    Final-year major project WebUI to run an LLM-powered browser agent with optional MCP tools.
                  </p>
                  <div class="hero-badges">
                    <span class="badge"><span class="badge-dot"></span> Live steps • screenshots • history</span>
                    <span class="badge">Configurable LLM + browser settings</span>
                  </div>
                </div>
                """
            )

            with gr.Tabs() as tabs:
                with gr.TabItem("Agent Settings"):
                    create_agent_settings_tab(ui_manager)

                with gr.TabItem("Browser Settings"):
                    create_browser_settings_tab(ui_manager)

                with gr.TabItem("Run Agent"):
                    create_browser_use_agent_tab(ui_manager)



    return demo
