def summarize_assets(campaigns: dict):
    return [{"name": k, "chars": len(v), "preview": v[:160]} for k, v in campaigns.items()]
