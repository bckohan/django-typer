"""
Help type labels for collections of fixed length tuples with parsers. Typer supports
these as options as of 0.32.
"""

import typing as t

import typer

from django_typer.management import TyperCommand


def named(value):
    return value.upper()


class Command(TyperCommand):
    def handle(
        self,
        pairs: t.Annotated[
            list[tuple[str, str]] | None, typer.Option(parser=named)
        ] = None,
    ):
        return repr(pairs)
