from linkedin_agent.llm import PostGenerator
from linkedin_agent.linkedin_api import LinkedInClient
from linkedin_agent.storage import DraftStore


class LinkedInAgent:
    def __init__(self, store: DraftStore, generator: PostGenerator, linkedin: LinkedInClient) -> None:
        self.store = store
        self.generator = generator
        self.linkedin = linkedin

    def create_draft(self, topic: str):
        content = self.generator.generate(topic)
        return self.store.create_draft(topic=topic, content=content)

    def approve(self, draft_id: int):
        return self.store.set_status(draft_id, "approved")

    def publish(self, draft_id: int, force: bool = False) -> str:
        draft = self.store.get_draft(draft_id)
        if draft.status != "approved" and not force:
            raise ValueError("Draft must be approved before publish. Use --force to bypass.")

        post_id = self.linkedin.create_text_post(draft.content)
        self.store.set_status(draft_id, "published")
        return post_id
