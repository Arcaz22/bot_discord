from fastapi import APIRouter, Request, Header, HTTPException
from app.application.services.notifier import NotifierService

router = APIRouter(prefix="/webhooks", tags=["Automation"])

@router.post("/github")
async def github_webhook(
    request: Request,
    x_github_event: str = Header(None) # Header wajib dari GitHub
):
    if not x_github_event:
        raise HTTPException(status_code=400, detail="Missing X-GitHub-Event header")

    try:
        payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    result = await NotifierService.process_github_event(x_github_event, payload)

    return result

@router.post("/trello")
async def trello_webhook(request: Request):
    if request.method == "HEAD":
        return {"status": "ok"}

    payload = await request.json()

    return {"status": "received"}
