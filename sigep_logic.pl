
% Hechos: resultados ejecutados
ejecutado(monto, 4000).
ejecutado(operaciones, 8).

% Hechos: metas establecidas
meta(monto, 5000).
meta(operaciones, 8).

% Regla: indicador que cumple la meta
meta_cumplida(Indicador) :-
    ejecutado(Indicador, Valor),
    meta(Indicador, Objetivo),
    Valor >= Objetivo.

% Regla: indicador que tiene la meta pendiente
meta_pendiente(Indicador) :-
    ejecutado(Indicador, Valor),
    meta(Indicador, Objetivo),
    Valor < Objetivo.
