"""Example sentences from Tatoeba – data for Emkay's teachers.

Data only, no code that runs: teacher-core finds it through the
``ovos.teacher.data`` entry point (``ovos_teacher_core.data.get("tatoeba")``).
The files in ``data/`` are licensed CC BY 2.0 FR (see LICENSE and CREDITS.md).
"""
from os.path import dirname, join

DATA = {"path": join(dirname(__file__), "data"),
        "license": "CC BY 2.0 FR",
        "credit": "Sentences from Tatoeba (tatoeba.org), written and translated by its contributors"}
