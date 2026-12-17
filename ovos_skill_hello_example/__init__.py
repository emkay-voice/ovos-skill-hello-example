"""My first OpenVoiceOS skill.

Say "hello from my skill" and Emkay answers - with a happy face, and the
answer on the screen. Change the sentences in locale/<language>/hello.intent,
the answer in hello.dialog, and the code below - save, and Emkay (in the
Emkay panel in VS Code) runs the new version right away.
"""
from ovos_bus_client.message import Message
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class HelloSkill(OVOSSkill):

    @intent_handler("hello.intent")
    def handle_hello(self, message):
        """Someone said one of the sentences in hello.intent."""
        answer = self.dialog_renderer.render("hello")
        # the face: an expression for a moment - happy, proud, wink, laughing …
        self.bus.emit(Message("ovos.face.expression", {"name": "happy", "seconds": 3}))
        # the screen: a page of your own, as data (ovos-page/1) - a heading,
        # a text, a big number, a list, buttons. A screen that doesn't know
        # pages shows the title and the text.
        self.gui["page"] = {"format": "ovos-page/1", "children": [
            {"type": "big", "text": "👋"},
            {"type": "text", "text": "{{answer}}", "size": "large"},
        ]}
        self.gui["answer"] = self.gui["text"] = answer
        self.gui["title"] = ""
        self.gui.show_page("SYSTEM_page")
        self.speak(answer)
