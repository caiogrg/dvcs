unit wrapdvsapi;

interface
procedure register;

implementation

uses dvsapi, dvsapglb, pyapi, wrappers;

function pySapiNumVozes(self: pPyObject): pPyObject;
cdecl;
begin
  pySapiNumVozes := pyLong_fromLong(sapiNumVozes);
end;

function pySapiInfo(self: pPyObject; args: pPyObject): pPyObject;
cdecl;
var
  nvoz: integer;
  info: TInfoSAPI;
begin
  pySapiInfo := nil;
  if PyArg_ParseTuple(args, 'i', @nvoz) = 0 then exit;
  sapiInfo(nvoz, info);
  pySapiInfo := converteStringparaOPython(info.nomeVoz);
end;

// devolve [velocidade, tom, minVeloc, maxVeloc, minTom, maxTom] da voz em uso.
// Cada tipo de SAPI tem sua faixa. Só chamar se SAPIPresente for verdadeiro.
function pySapiPegaParam(self: pPyObject): pPyObject;
cdecl;
var
  p: TParamVoz;
  lista: pPyObject;
begin
  sapiPegaParam(p);
  lista := PyList_New(0);
  PyList_Append(lista, pyLong_fromLong(p.velocidade));
  PyList_Append(lista, pyLong_fromLong(p.tom));
  PyList_Append(lista, pyLong_fromLong(p.minVeloc));
  PyList_Append(lista, pyLong_fromLong(p.maxVeloc));
  PyList_Append(lista, pyLong_fromLong(p.minTom));
  PyList_Append(lista, pyLong_fromLong(p.maxTom));
  pySapiPegaParam := lista;
end;

var
  Methods: array[0..3] of PyMethodDef;

procedure register;
begin
  Methods[0].name := 'sapiNumVozes';
  Methods[0].meth := @pySapiNumVozes;
  Methods[0].flags := METH_NOARGS;
  Methods[0].doc := 'Retorna a quantidade de vozes SAPI disponíveis';
  Methods[1].name := 'sapiInfo';
  Methods[1].meth := @pySapiInfo;
  Methods[1].flags := METH_VARARGS;
  Methods[1].doc := 'Retorna o nome da voz SAPI pelo índice';
  Methods[2].name := 'sapiPegaParam';
  Methods[2].meth := @pySapiPegaParam;
  Methods[2].flags := METH_NOARGS;
  Methods[2].doc := 'Retorna velocidade, tom e as faixas da voz atual';
  Methods[3].name := nil;
  Methods[3].meth := nil;
  Methods[3].flags := 0;
  Methods[3].doc := nil;
  copiaFuncoes(@Methods[0]);
end;

end.

