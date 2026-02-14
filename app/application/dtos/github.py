from pydantic import BaseModel, Field
from typing import List, Optional

class GitHubUser(BaseModel):
    name: str = "Ghost"
    login: str = "ghost"
    avatar_url: Optional[str] = None

class Repository(BaseModel):
    full_name: str
    html_url: str

class Commit(BaseModel):
    id: str
    message: str
    url: str
    author: GitHubUser
    timestamp: Optional[str] = None

class PullRequest(BaseModel):
    number: int
    title: str
    user: GitHubUser
    html_url: str
    state: str
    merged: bool = False
    body: Optional[str] = None

class PushPayload(BaseModel):
    ref: str
    repository: Repository
    pusher: GitHubUser
    commits: List[Commit] = []
    compare: str

class PullRequestPayload(BaseModel):
    action: str
    repository: Repository
    pull_request: PullRequest
    sender: GitHubUser
