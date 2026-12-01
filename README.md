# cce395-spring-lab

Mass-spring-damper simulator for the CCE 395 / MTE 395 Claude Code lab.

**Some tests fail on purpose.** Your job in the lab is to find out why, with Claude Code.

## Setup
```bash
git clone https://github.com/MarounAttiehAUST/cce395-spring-lab.git
cd cce395-spring-lab
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run
```bash
python -m pytest -q      # run the tests
python -m msd run        # print the metrics, save results/step.csv and step.png
```

The model and the expected values are in [MODEL.md](MODEL.md).
