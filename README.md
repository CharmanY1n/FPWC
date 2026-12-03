# FPWC

**Foresighted Planning with World Model-Driven Code Execution** is a planning framework for Android device-control agents. It builds a graph of screens and transitions, plans a sequence of actions on that graph, and revises the plan when the device returns an unexpected screen.

[Paper and citation](https://aclanthology.org/2025.findings-emnlp.213/) · [Conference video](https://aclanthology.org/2025.findings-emnlp.213.mp4) · [Demo](#demo)

## Result

In the paper’s simulated device-control evaluation, FPWC achieved a **44.4% relative improvement in task success rate** over the strongest baseline reported in that comparison. The paper also reports experiments on physical devices. [Evaluation tables and setup](https://aclanthology.org/2025.findings-emnlp.213.pdf)

## Demo

https://github.com/user-attachments/assets/dffb17d3-cf1c-40e0-ab53-5aaa5f88fe9f

[Open the recording in the repository](demo.mp4)

## Follow an action through the code

1. [Task executor](scripts/task_executor.py) builds the initial graph and plan, executes actions and uses new observations to revise them.
2. [Android controller](scripts/and_controller.py) communicates with the device through ADB and retrieves screenshots and UI elements.
3. [Prompts](scripts/prompts.py) and [model interface](scripts/model.py) specify what the planner sees and how its response is parsed.

## Research setup

The experiments use Python, an Android device with USB debugging enabled, and a vision-capable model endpoint. Install [Android Debug Bridge](https://developer.android.com/tools/adb), connect the device and check that `adb devices` lists it as authorized.

```bash
git clone https://github.com/CharmanY1n/FPWC.git
cd FPWC
python -m pip install -r requirements.txt
```

Choose a vision-capable model and endpoint in [config.yaml](config.yaml). Set `OPENAI_API_KEY` in your shell. Open the target app on a dedicated test device, then run a task from the checkout:

```bash
python run.py --app Settings --task_desc "Open the display settings"
```

Use `python run.py --help` to list options without connecting a device. Each run writes its graph, plans and device observations under `tasks/`. The research executor runs model-generated Python on the host and sends screenshots to the configured endpoint. Use an isolated host and a test device with sample data.

For benchmark evaluation, install [MobileAgentBench](https://github.com/MobileAgentBench/mobile-agent-bench), configure its device environment, and adapt the log and configuration paths in the [benchmark adapter](scripts/TestAgent.py) to your checkout.
