"""Only package the localized example screenshots linked from the offline reader."""
from PyInstaller import isolated


@isolated.decorate
def guide_data():
    from trimui.guide_images import bundled_paths

    return [(str(path.resolve()), path.parent.as_posix()) for path in bundled_paths()]


datas = guide_data()
