from dataclasses import dataclass, field
import json
import re


@dataclass
class Router:
    contact_to_customer: dict
    lookup: object
    handled: set = field(default_factory=set)
    handoff: set = field(default_factory=set)

    def route(self, event):
        if (event.get("event") != "message_created" or event.get("message_type") != "incoming"
                or event.get("private") or event.get("sender", {}).get("type") != "contact"):
            return {"action": "ignore"}
        conversation = event["conversation"]["id"]
        key = (conversation, event["id"])
        if key in self.handled or conversation in self.handoff:
            return {"action": "ignore"}
        self.handled.add(key)
        order = re.fullmatch(r"ORDER ([A-Z0-9-]{1,30})", event.get("content", "").strip())
        customer = self.contact_to_customer.get(event["sender"]["id"])
        if order is None or customer is None:
            return self.transfer(conversation)
        try:
            status = self.lookup(customer, order[1])
        except TimeoutError:
            return self.transfer(conversation)
        return {"action": "reply", "status": status or "not available"}

    def transfer(self, conversation):
        self.handoff.add(conversation)
        return {"action": "handoff", "conversation": conversation}


def simulate():
    def lookup(customer, order):
        if order == "DELAY":
            raise TimeoutError()
        return {("alice","ORD1"):"shipped"}.get((customer,order))

    def event(message, contact, content):
        return {"event":"message_created","message_type":"incoming","private":False,"id":message,
                "conversation":{"id":contact},"sender":{"id":contact,"type":"contact"},"content":content}

    router = Router({1:"alice",2:"bob"}, lookup)
    rows = [router.route(event(1,1,"ORDER ORD1")),router.route(event(1,1,"ORDER ORD1")),
            router.route(event(2,2,"ORDER ORD1")),router.route(event(3,1,"ORDER DELAY")),
            router.route(event(4,1,"ORDER ORD1"))]
    assert rows == [{"action":"reply","status":"shipped"},{"action":"ignore"},
                    {"action":"reply","status":"not available"},{"action":"handoff","conversation":1},
                    {"action":"ignore"}]
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    simulate()
