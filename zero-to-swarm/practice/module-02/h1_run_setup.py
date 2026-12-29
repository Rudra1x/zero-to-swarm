import json, secrets
from datetime import datetime
from pathlib import Path
import yaml

RUNS_DIR = Path("runs")

def start_run(config:dict)-> tuple[str, Path]:
    run_id = datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + secrets.token_hex(2)


    run_dir = RUNS_DIR / run_id
    run_dir.mkdir(parents=True, exist_ok = False)
    (run_dir / "config.json").write_text(json.dumps(config, indent=2))
    return run_id, run_dir

def finish_run(run_dir: Path, record: dict)-> None:
    record["ended_at"] = datetime.now().isoformat(timespec="seconds")
    (run_dir / "result.json").write_text(json.dumps(record, indent=2))

def fake_agent(question: str)-> str:
    raise RuntimeError("DeepSeek 503")     # 🔨 break
    return "Tokyo is in Japan, Bangkok is in Thailand."

def load_config(path: str)-> dict:
    config = yaml.safe_load(Path(path).read_text())
    for key in ("model", "max_steps", "question"):
        if key not in config:
            raise ValueError(f"config.yaml is missing '{key}'")
    return config


if __name__ == "__main__":
    config = load_config(Path(__file__).parent / "config.yaml")
    run_id, run_dir = start_run(config)
    record = {"run_id": run_id, "started_at": datetime.now().isoformat(timespec="seconds"),
              "answer": None, "stop_reason": "crashed"}
    try:
        record["answer"] = fake_agent(config["question"])
        record["stop_reason"] = "done"
    except Exception as e:
        record["error"] = f"{type(e).__name__}: {e}"
        raise
    finally:
        finish_run(run_dir, record)
        print("saved:", run_dir / "result.json")