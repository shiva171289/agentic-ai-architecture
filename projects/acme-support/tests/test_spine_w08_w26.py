from core.a2a import PartsQuote, RequestParts, handle_request
from core.approval import ApprovalQueue
from core.blackboard import Blackboard
from core.case_agent import CaseAgent
from core.durable import DurableStore, SagaCursor
from core.events import EventBus, TicketCreated
from core.handoff import build_handoff
from core.kg import policy_for_symptom, traverse
from core.memory import ThreadMemory
from core.mcp_registry import default_registry
from core.platform import health_check
from core.quarter_metrics import q1_summary
from core.retrieval.gate import needs_retrieval
from core.saga import SagaStep, run_saga
from core.supervisor import run_supervisor, warranty_dispute_team
from core.react import ToolCall
from core.tools_registry import invoke


def test_tools_registry_invoke():
    r = invoke(ToolCall("get_order_status", {"order_id": "ORD-1001"}))
    assert r.ok
    assert "ORD-1001" in r.content


def test_mcp_discover():
    assert "get_order_status" in default_registry().discover_tools()


def test_retrieval_gate_skips_when_context_rich():
    assert not needs_retrieval("refund?", "policy: 30 day warranty applies")


def test_memory_trim():
    m = ThreadMemory("cust-1")
    for i in range(5):
        m.add_turn(f"q{i}", f"a{i}")
    assert m.messages


def test_supervisor_routes_policy():
    out = run_supervisor("warranty on widget refund")
    assert "Policy" in out


def test_warranty_team():
    assert warranty_dispute_team().lead == "WarrantyDisputeLead"


def test_handoff_envelope():
    env = build_handoff(customer_id="C-1", summary="angry customer")
    assert env.to_dict()["customer_id"] == "C-1"


def test_blackboard_append():
    bb = Blackboard()
    bb.append_evidence("7041", "receipt.pdf")
    assert bb.get_or_create("7041").evidence


def test_case_checkpoint():
    agent = CaseAgent("CASE-1")
    agent.checkpoint(2, {"step": "inventory"})
    assert agent.resume_from(1) == 0


def test_a2a_quote():
    msg = RequestParts("ORD-1", "MOTOR-42", "cid-1")
    quote = handle_request(msg, {"MOTOR-42": 3})
    assert isinstance(quote, PartsQuote)
    assert quote.available


def test_event_idempotent():
    bus = EventBus()
    ev = TicketCreated("T-1", "high", "C-9")

    def h(e):
        return f"handled {e.ticket_id}"

    assert bus.publish(ev, h)
    assert not bus.publish(ev, h)


def test_saga_compensates():
    log: list[str] = []

    def pay():
        log.append("pay")

    def ship():
        log.append("ship")
        raise RuntimeError("stock out")

    def undo_pay():
        log.append("undo-pay")

    run = run_saga(
        [
            SagaStep("pay", pay, undo_pay),
            SagaStep("ship", ship, lambda: None),
        ]
    )
    assert run.failed
    assert "undo-pay" in log


def test_durable_cursor():
    store = DurableStore()
    store.save(SagaCursor("s1", 2))
    assert store.load("s1").step_index == 2


def test_approval_queue():
    q = ApprovalQueue(threshold_usd=500)
    assert q.submit("R-1", 2000.0, {}) is not None
    assert q.submit("R-2", 10.0, {}) is None


def test_kg_traverse():
    assert traverse("product:widget-pro", "symptom")
    assert policy_for_symptom("symptom:overheating") == "policy:return-within-30"


def test_q1_summary():
    assert q1_summary(tests=42).weeks_shipped == 13


def test_v2_health():
    hc = health_check()
    assert hc["mcp_tools"] and hc["hitl_queued"]