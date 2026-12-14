"""Tests run exclusively on disposable fixtures."""
import os
import tempfile

# macOS links /var and /tmp into /private, and the app refuses paths through links.
tempfile.tempdir = os.path.realpath(tempfile.gettempdir())
