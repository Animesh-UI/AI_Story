def split_story_into_scenes(story):

    scenes = []

    parts = story.split("Scene")

    for p in parts:

        p = p.strip()

        if len(p) > 5:
            scenes.append("Scene " + p)

    return scenes
