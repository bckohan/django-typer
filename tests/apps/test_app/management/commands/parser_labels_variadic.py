"""
Help type labels for collection parameters with parsers, other than lists. Typer
supports these collections as of 0.31.
"""

import typing as t

import typer

from django_typer.management import TyperCommand


def named(value):
    return value.upper()


class Command(TyperCommand):
    def handle(
        self,
        names: t.Annotated[tuple[str, ...], typer.Argument(parser=named)],
        uniques: t.Annotated[set[str] | None, typer.Option(parser=named)] = None,
        frozen: t.Annotated[frozenset[str] | None, typer.Option(parser=named)] = None,
    ):
        return repr((names, uniques, frozen))
