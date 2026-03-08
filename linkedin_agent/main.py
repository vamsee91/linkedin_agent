import argparse
import textwrap

from linkedin_agent.agent import LinkedInAgent
from linkedin_agent.config import get_settings
from linkedin_agent.llm import PostGenerator
from linkedin_agent.linkedin_api import LinkedInClient
from linkedin_agent.storage import DraftStore


def build_agent() -> LinkedInAgent:
    settings = get_settings()
    store = DraftStore(settings.db_path)
    generator = PostGenerator(settings.openai_api_key, settings.openai_model)
    linkedin = LinkedInClient(
        access_token=settings.linkedin_access_token,
        api_version=settings.linkedin_api_version,
        person_urn=settings.linkedin_person_urn,
    )
    return LinkedInAgent(store=store, generator=generator, linkedin=linkedin)


def cmd_draft(args: argparse.Namespace) -> None:
    agent = build_agent()
    draft = agent.create_draft(args.topic)
    print(f"Created draft #{draft.id} ({draft.status})")
    print("-" * 60)
    print(textwrap.fill(draft.content, width=90))


def cmd_list(_: argparse.Namespace) -> None:
    settings = get_settings()
    store = DraftStore(settings.db_path)
    drafts = store.list_drafts()
    if not drafts:
        print("No drafts yet.")
        return

    for d in drafts:
        print(f"#{d.id} [{d.status}] {d.created_at.isoformat()} | topic={d.topic}")


def cmd_approve(args: argparse.Namespace) -> None:
    settings = get_settings()
    store = DraftStore(settings.db_path)
    draft = store.set_status(args.id, "approved")
    print(f"Draft #{draft.id} marked as {draft.status}")


def cmd_publish(args: argparse.Namespace) -> None:
    agent = build_agent()
    post_id = agent.publish(args.id, force=args.force)
    print(f"Published draft #{args.id}: {post_id}")


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="LinkedIn posting agent")
    sub = parser.add_subparsers(dest="command", required=True)

    draft = sub.add_parser("draft", help="Generate a post draft")
    draft.add_argument("--topic", required=True, help="Post topic")
    draft.set_defaults(func=cmd_draft)

    list_cmd = sub.add_parser("list", help="List drafts")
    list_cmd.set_defaults(func=cmd_list)

    approve = sub.add_parser("approve", help="Approve draft")
    approve.add_argument("--id", type=int, required=True, help="Draft ID")
    approve.set_defaults(func=cmd_approve)

    publish = sub.add_parser("publish", help="Publish draft")
    publish.add_argument("--id", type=int, required=True, help="Draft ID")
    publish.add_argument("--force", action="store_true", help="Publish without approval")
    publish.set_defaults(func=cmd_publish)

    return parser


def main() -> None:
    parser = make_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
