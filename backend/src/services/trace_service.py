def as_timeline(trace):
    return [{"step": i + 1, **t.model_dump()} for i, t in enumerate(trace)]
