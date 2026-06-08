import json
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List, Optional


DB_PATH = Path(__file__).resolve().parents[1] / "ai_pulse_os.db"


def now_ts() -> float:
    return time.time()


def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def as_json(value: Any) -> str:
    if hasattr(value, "model_dump"):
        return json.dumps(value.model_dump(), default=str, ensure_ascii=False)

    if hasattr(value, "dict"):
        return json.dumps(value.dict(), default=str, ensure_ascii=False)

    return json.dumps(value, default=str, ensure_ascii=False)


def from_json(value: Optional[str], default: Any = None) -> Any:
    if value in (None, ""):
        return default

    try:
        return json.loads(value)
    except Exception:
        return default


def table_columns(cur, table_name: str) -> List[str]:
    cur.execute(f"PRAGMA table_info({table_name})")
    return [row[1] for row in cur.fetchall()]


def drop_incompatible_tables(cur):
    expected_columns = {
        "runs": ["run_id", "created_at", "updated_at", "status", "executive_report", "payload"],
        "agent_runs": ["run_id", "created_at", "executive_report"],
        "signals": ["id", "run_id", "created_at", "payload"],
        "researched_signals": ["id", "run_id", "source_signal_id", "created_at", "payload"],
        "ranked_signals": ["id", "run_id", "final_score", "created_at", "payload"],
        "business_impact_scores": ["id", "run_id", "signal_id", "created_at", "payload"],
        "audience_segments": ["id", "run_id", "audience", "created_at", "payload"],
        "generated_assets": [
            "asset_id",
            "run_id",
            "asset_type",
            "target_audience",
            "channel",
            "status",
            "created_at",
            "updated_at",
            "payload",
        ],
        "campaign_assets": ["run_id", "audience", "content"],
        "learning_recommendations": ["id", "run_id", "role", "created_at", "payload"],
        "publishing_queue": ["id", "run_id", "asset_id", "status", "created_at", "updated_at", "payload"],
        "publishing_actions": ["id", "run_id", "channel", "asset_id", "created_at", "payload"],
        "engagement_metrics": ["id", "run_id", "audience", "created_at", "payload"],
        "optimization_recommendations": ["id", "run_id", "created_at", "recommendation"],
        "executive_reports": ["id", "run_id", "created_at", "report"],
        "agent_trace": ["id", "run_id", "created_at", "agent", "status", "payload"],
    }

    for table_name, expected in expected_columns.items():
        cur.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,),
        )
        exists = cur.fetchone()

        if not exists:
            continue

        actual = table_columns(cur, table_name)

        if actual != expected:
            cur.execute(f"DROP TABLE IF EXISTS {table_name}")


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    drop_incompatible_tables(cur)

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS runs (
            run_id TEXT PRIMARY KEY,
            created_at REAL NOT NULL,
            updated_at REAL NOT NULL,
            status TEXT NOT NULL,
            executive_report TEXT,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS agent_runs (
            run_id TEXT PRIMARY KEY,
            created_at REAL,
            executive_report TEXT
        );

        CREATE TABLE IF NOT EXISTS signals (
            id TEXT,
            run_id TEXT,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS researched_signals (
            id TEXT,
            run_id TEXT,
            source_signal_id TEXT,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS ranked_signals (
            id TEXT,
            run_id TEXT,
            final_score REAL,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS business_impact_scores (
            id TEXT,
            run_id TEXT,
            signal_id TEXT,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS audience_segments (
            id TEXT,
            run_id TEXT,
            audience TEXT,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS generated_assets (
            asset_id TEXT PRIMARY KEY,
            run_id TEXT NOT NULL,
            asset_type TEXT,
            target_audience TEXT,
            channel TEXT,
            status TEXT,
            created_at REAL,
            updated_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS campaign_assets (
            run_id TEXT,
            audience TEXT,
            content TEXT
        );

        CREATE TABLE IF NOT EXISTS learning_recommendations (
            id TEXT,
            run_id TEXT,
            role TEXT,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS publishing_queue (
            id TEXT PRIMARY KEY,
            run_id TEXT,
            asset_id TEXT,
            status TEXT,
            created_at REAL,
            updated_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS publishing_actions (
            id TEXT PRIMARY KEY,
            run_id TEXT,
            channel TEXT,
            asset_id TEXT,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS engagement_metrics (
            id TEXT,
            run_id TEXT,
            audience TEXT,
            created_at REAL,
            payload TEXT
        );

        CREATE TABLE IF NOT EXISTS optimization_recommendations (
            id TEXT,
            run_id TEXT,
            created_at REAL,
            recommendation TEXT
        );

        CREATE TABLE IF NOT EXISTS executive_reports (
            id TEXT,
            run_id TEXT,
            created_at REAL,
            report TEXT
        );

        CREATE TABLE IF NOT EXISTS agent_trace (
            id TEXT,
            run_id TEXT,
            created_at REAL,
            agent TEXT,
            status TEXT,
            payload TEXT
        );
        """
    )

    conn.commit()
    conn.close()


def _model_to_json(value: Any) -> str:
    if hasattr(value, "model_dump_json"):
        return value.model_dump_json()

    return as_json(value)


def _get_attr_or_key(value: Any, name: str, default: Any = None) -> Any:
    if hasattr(value, name):
        return getattr(value, name)

    if isinstance(value, dict):
        return value.get(name, default)

    return default


def save_run(state):
    init_db()

    conn = get_conn()
    cur = conn.cursor()
    ts = now_ts()

    run_id = _get_attr_or_key(state, "run_id")

    if not run_id:
        run_id = f"run-{int(ts)}"

    executive_report = _get_attr_or_key(state, "executive_report", "")

    cur.execute(
        """
        INSERT OR REPLACE INTO runs
        (run_id, created_at, updated_at, status, executive_report, payload)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            run_id,
            ts,
            ts,
            "completed",
            executive_report,
            _model_to_json(state),
        ),
    )

    cur.execute(
        """
        INSERT OR REPLACE INTO agent_runs
        (run_id, created_at, executive_report)
        VALUES (?, ?, ?)
        """,
        (run_id, ts, executive_report),
    )

    raw_signals = _get_attr_or_key(state, "raw_signals", [])
    researched_signals = _get_attr_or_key(state, "researched_signals", [])
    ranked_signals = _get_attr_or_key(state, "ranked_signals", [])
    business_impact_scores = _get_attr_or_key(state, "business_impact_scores", {})
    audience_segments = _get_attr_or_key(state, "audience_segments", {})
    generated_assets = _get_attr_or_key(state, "generated_assets", [])
    learning_recommendations = _get_attr_or_key(state, "learning_recommendations", [])
    publishing_plan = _get_attr_or_key(state, "publishing_plan", [])
    publishing_actions = _get_attr_or_key(state, "publishing_actions", [])
    engagement_metrics = _get_attr_or_key(state, "engagement_metrics", [])
    optimization_recommendations = _get_attr_or_key(state, "optimization_recommendations", [])
    agent_trace = _get_attr_or_key(state, "agent_trace", [])

    for signal in raw_signals:
        signal_id = _get_attr_or_key(signal, "id", f"signal-{time.time_ns()}")

        cur.execute(
            """
            INSERT INTO signals
            (id, run_id, created_at, payload)
            VALUES (?, ?, ?, ?)
            """,
            (
                signal_id,
                run_id,
                ts,
                _model_to_json(signal),
            ),
        )

    for researched in researched_signals:
        researched_id = _get_attr_or_key(researched, "id", f"research-{time.time_ns()}")
        source_signal_id = _get_attr_or_key(researched, "source_signal_id", "")

        cur.execute(
            """
            INSERT INTO researched_signals
            (id, run_id, source_signal_id, created_at, payload)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                researched_id,
                run_id,
                source_signal_id,
                ts,
                _model_to_json(researched),
            ),
        )

    for ranked in ranked_signals:
        ranked_id = _get_attr_or_key(ranked, "id", f"ranked-{time.time_ns()}")
        final_score = _get_attr_or_key(ranked, "final_score", 0)

        cur.execute(
            """
            INSERT INTO ranked_signals
            (id, run_id, final_score, created_at, payload)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                ranked_id,
                run_id,
                final_score,
                ts,
                _model_to_json(ranked),
            ),
        )

    if isinstance(business_impact_scores, dict):
        impact_items = business_impact_scores.items()
    else:
        impact_items = [
            (
                _get_attr_or_key(item, "signal_id", _get_attr_or_key(item, "id", f"impact-{idx}")),
                item,
            )
            for idx, item in enumerate(business_impact_scores)
        ]

    for signal_id, payload in impact_items:
        cur.execute(
            """
            INSERT INTO business_impact_scores
            (id, run_id, signal_id, created_at, payload)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                f"impact-{run_id}-{signal_id}",
                run_id,
                signal_id,
                ts,
                as_json(payload),
            ),
        )

    if isinstance(audience_segments, dict):
        audience_items = audience_segments.items()
    else:
        audience_items = [
            (
                _get_attr_or_key(item, "audience", f"audience-{idx}"),
                item,
            )
            for idx, item in enumerate(audience_segments)
        ]

    for audience, payload in audience_items:
        safe_audience = str(audience).replace(" ", "-").lower()

        cur.execute(
            """
            INSERT INTO audience_segments
            (id, run_id, audience, created_at, payload)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                f"aud-{run_id}-{safe_audience}",
                run_id,
                audience,
                ts,
                as_json(
                    {
                        "audience": audience,
                        "value": payload,
                    }
                ),
            ),
        )

    for asset in generated_assets:
        asset_id = _get_attr_or_key(asset, "asset_id", f"asset-{time.time_ns()}")
        asset_type = _get_attr_or_key(asset, "asset_type", "Content Asset")
        target_audience = _get_attr_or_key(asset, "target_audience", "Enterprise")
        channel = _get_attr_or_key(asset, "channel", "Internal Portal")
        status = _get_attr_or_key(asset, "status", "needs_approval")
        body = _get_attr_or_key(asset, "body", "")

        cur.execute(
            """
            INSERT OR REPLACE INTO generated_assets
            (asset_id, run_id, asset_type, target_audience, channel, status, created_at, updated_at, payload)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                asset_id,
                run_id,
                asset_type,
                target_audience,
                channel,
                status,
                ts,
                ts,
                _model_to_json(asset),
            ),
        )

        cur.execute(
            """
            INSERT INTO campaign_assets
            (run_id, audience, content)
            VALUES (?, ?, ?)
            """,
            (
                run_id,
                asset_type,
                body,
            ),
        )

    for rec in learning_recommendations:
        role = _get_attr_or_key(rec, "role", "unknown")
        safe_role = str(role).replace(" ", "-").lower()

        cur.execute(
            """
            INSERT INTO learning_recommendations
            (id, run_id, role, created_at, payload)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                f"learn-{run_id}-{safe_role}-{time.time_ns()}",
                run_id,
                role,
                ts,
                as_json(rec),
            ),
        )

    for item in publishing_plan:
        asset_id = _get_attr_or_key(item, "asset_id", f"asset-{time.time_ns()}")
        status = _get_attr_or_key(item, "status", "waiting_for_approval")

        cur.execute(
            """
            INSERT OR REPLACE INTO publishing_queue
            (id, run_id, asset_id, status, created_at, updated_at, payload)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                f"queue-{asset_id}",
                run_id,
                asset_id,
                status,
                ts,
                ts,
                as_json(item),
            ),
        )

    for idx, action in enumerate(publishing_actions):
        asset_id = _get_attr_or_key(action, "asset_id", f"asset-{idx}")
        channel = _get_attr_or_key(action, "channel", "unknown")
        action_id = f"pub-{run_id}-{idx}-{time.time_ns()}"

        cur.execute(
            """
            INSERT OR REPLACE INTO publishing_actions
            (id, run_id, channel, asset_id, created_at, payload)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                action_id,
                run_id,
                channel,
                asset_id,
                ts + idx / 1000,
                as_json(action),
            ),
        )

    for metric in engagement_metrics:
        audience = _get_attr_or_key(metric, "audience", "unknown")

        cur.execute(
            """
            INSERT INTO engagement_metrics
            (id, run_id, audience, created_at, payload)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                f"metric-{run_id}-{str(audience).replace(' ', '-').lower()}-{time.time_ns()}",
                run_id,
                audience,
                ts,
                as_json(metric),
            ),
        )

    for idx, recommendation in enumerate(optimization_recommendations):
        cur.execute(
            """
            INSERT INTO optimization_recommendations
            (id, run_id, created_at, recommendation)
            VALUES (?, ?, ?, ?)
            """,
            (
                f"opt-{run_id}-{idx}",
                run_id,
                ts,
                str(recommendation),
            ),
        )

    cur.execute(
        """
        INSERT INTO executive_reports
        (id, run_id, created_at, report)
        VALUES (?, ?, ?, ?)
        """,
        (
            f"report-{run_id}",
            run_id,
            ts,
            str(executive_report),
        ),
    )

    for idx, trace in enumerate(agent_trace):
        agent = _get_attr_or_key(trace, "agent", _get_attr_or_key(trace, "name", "unknown_agent"))
        status = _get_attr_or_key(trace, "status", "completed")

        cur.execute(
            """
            INSERT INTO agent_trace
            (id, run_id, created_at, agent, status, payload)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                f"trace-{run_id}-{idx}",
                run_id,
                ts + idx / 1000,
                agent,
                status,
                _model_to_json(trace),
            ),
        )

    conn.commit()
    conn.close()


def _asset_row_to_dict(row) -> Dict[str, Any]:
    d = dict(row)
    payload = from_json(d.pop("payload", None), {})

    if not isinstance(payload, dict):
        payload = {}

    payload.update({k: v for k, v in d.items() if k not in payload})

    return payload


def list_runs() -> List[Dict[str, Any]]:
    init_db()

    conn = get_conn()
    cur = conn.cursor()

    rows = cur.execute(
        """
        SELECT run_id, created_at, updated_at, status, executive_report
        FROM runs
        ORDER BY created_at DESC
        """
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]


def get_run(run_id: str) -> Optional[Dict[str, Any]]:
    init_db()

    conn = get_conn()
    cur = conn.cursor()

    row = cur.execute(
        """
        SELECT *
        FROM runs
        WHERE run_id = ?
        """,
        (run_id,),
    ).fetchone()

    conn.close()

    if not row:
        return None

    data = dict(row)
    data["payload"] = from_json(data.get("payload"), {})

    return data


def list_assets() -> List[Dict[str, Any]]:
    init_db()

    conn = get_conn()
    cur = conn.cursor()

    rows = cur.execute(
        """
        SELECT *
        FROM generated_assets
        ORDER BY created_at DESC
        """
    ).fetchall()

    conn.close()

    return [_asset_row_to_dict(row) for row in rows]


def get_asset(asset_id: str) -> Optional[Dict[str, Any]]:
    init_db()

    conn = get_conn()
    cur = conn.cursor()

    row = cur.execute(
        """
        SELECT *
        FROM generated_assets
        WHERE asset_id = ?
        """,
        (asset_id,),
    ).fetchone()

    conn.close()

    return _asset_row_to_dict(row) if row else None


def update_asset_status(asset_id: str, status: str) -> Optional[Dict[str, Any]]:
    init_db()

    asset = get_asset(asset_id)

    if not asset:
        return None

    asset["status"] = status

    ts = now_ts()

    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE generated_assets
        SET status = ?, updated_at = ?, payload = ?
        WHERE asset_id = ?
        """,
        (
            status,
            ts,
            as_json(asset),
            asset_id,
        ),
    )

    queue_status = status

    cur.execute(
        """
        UPDATE publishing_queue
        SET status = ?, updated_at = ?
        WHERE asset_id = ?
        """,
        (
            queue_status,
            ts,
            asset_id,
        ),
    )

    conn.commit()
    conn.close()

    return asset


def list_publishing_queue() -> List[Dict[str, Any]]:
    init_db()

    conn = get_conn()
    cur = conn.cursor()

    rows = cur.execute(
        """
        SELECT *
        FROM publishing_queue
        ORDER BY created_at DESC
        """
    ).fetchall()

    conn.close()

    result = []

    for row in rows:
        item = dict(row)
        item["payload"] = from_json(item.get("payload"), {})
        result.append(item)

    return result


def save_publishing_action(run_id: str, asset_id: str, action: Dict[str, Any]) -> Dict[str, Any]:
    init_db()

    ts = now_ts()
    action_id = f"pub-{run_id}-{asset_id}-{time.time_ns()}"
    channel = action.get("channel", "unknown")

    action_payload = dict(action)
    action_payload["id"] = action_id
    action_payload["run_id"] = run_id
    action_payload["asset_id"] = asset_id
    action_payload["created_at"] = ts

    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT OR REPLACE INTO publishing_actions
        (id, run_id, channel, asset_id, created_at, payload)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            action_id,
            run_id,
            channel,
            asset_id,
            ts,
            as_json(action_payload),
        ),
    )

    conn.commit()
    conn.close()

    return action_payload


def get_agent_trace(run_id: str) -> List[Dict[str, Any]]:
    init_db()

    conn = get_conn()
    cur = conn.cursor()

    rows = cur.execute(
        """
        SELECT *
        FROM agent_trace
        WHERE run_id = ?
        ORDER BY created_at ASC
        """,
        (run_id,),
    ).fetchall()

    conn.close()

    trace_items = []

    for row in rows:
        row_dict = dict(row)
        payload = from_json(row_dict.get("payload"), row_dict)

        if isinstance(payload, dict):
            payload.setdefault("agent", row_dict.get("agent"))
            payload.setdefault("status", row_dict.get("status"))
            payload.setdefault("created_at", row_dict.get("created_at"))
            trace_items.append(payload)
        else:
            trace_items.append(row_dict)

    return trace_items


def list_agent_trace(run_id: str) -> List[Dict[str, Any]]:
    return get_agent_trace(run_id)