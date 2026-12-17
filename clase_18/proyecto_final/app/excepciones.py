"""Errores de negocio: los lanzan los services y los traducen a HTTP las rutas."""


class ErrorValidacion(Exception):
    """Los datos no son válidos o la operación no está permitida."""


class NoEncontrado(Exception):
    """El registro solicitado no existe."""
