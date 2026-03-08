import requests


class LinkedInClient:
    def __init__(self, access_token: str, api_version: str, person_urn: str | None = None) -> None:
        if not access_token:
            raise ValueError("LINKEDIN_ACCESS_TOKEN is missing")
        self.access_token = access_token
        self.api_version = api_version
        self.person_urn = person_urn

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "LinkedIn-Version": self.api_version,
            "X-Restli-Protocol-Version": "2.0.0",
        }

    def resolve_person_urn(self) -> str:
        if self.person_urn:
            return self.person_urn

        response = requests.get("https://api.linkedin.com/v2/me", headers=self._headers(), timeout=20)
        response.raise_for_status()
        data = response.json()
        person_id = data.get("id")
        if not person_id:
            raise ValueError("Could not resolve LinkedIn member id from /v2/me")
        return f"urn:li:person:{person_id}"

    def create_text_post(self, text: str) -> str:
        author = self.resolve_person_urn()
        payload = {
            "author": author,
            "commentary": text,
            "visibility": "PUBLIC",
            "distribution": {
                "feedDistribution": "MAIN_FEED",
                "targetEntities": [],
                "thirdPartyDistributionChannels": [],
            },
            "lifecycleState": "PUBLISHED",
            "isReshareDisabledByAuthor": False,
        }

        response = requests.post(
            "https://api.linkedin.com/rest/posts",
            headers=self._headers(),
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        data = response.json()

        post_urn = data.get("id") or response.headers.get("x-restli-id", "")
        if not post_urn:
            return "published"
        return post_urn
