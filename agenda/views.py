import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.utils.dateparse import parse_date, parse_time
from django.views.decorators.csrf import csrf_exempt

from .models import Compromisso
# Create your views here.


def compromisso_para_dict(compromisso):
    return {
        "id": compromisso.id,
        "titulo": compromisso.titulo,
        "descricao": compromisso.descricao,
        "data": compromisso.data.isoformat(),
        "horario": compromisso.horario.strftime("%H:%M"),
        "concluido": compromisso.concluido,
    }
    
def ler_json(request):
    try:
        dados = json.loads(request.body)
    except ValueError:
        return None
    if not isinstance(dados, dict):
        return None
    return dados


def converter_data(texto):
    try:
        return parse_date(str(texto))
    except ValueError:
        return None


def converter_horario(texto):
    try:
        return parse_time(str(texto))
    except ValueError:
        return None


@csrf_exempt
def compromissos(request):
    if request.method == "GET":
        lista = []
        for compromisso in Compromisso.objects.all().order_by("data", "horario"):
            lista.append(compromisso_para_dict(compromisso))
        return JsonResponse({"compromissos": lista})

    if request.method == "POST":
        dados = ler_json(request)
        if dados is None:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["titulo", "data", "horario"]:
            if not dados.get(campo):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."}, status=400
                )

        data = converter_data(dados["data"])
        if data is None:
            return JsonResponse(
                {"erro": "Data inválida. Use o formato AAAA-MM-DD."}, status=400
            )

        horario = converter_horario(dados["horario"])
        if horario is None:
            return JsonResponse(
                {"erro": "Horário inválido. Use o formato HH:MM."}, status=400
            )

        compromisso = Compromisso.objects.create(
            titulo=dados["titulo"],
            descricao=dados.get("descricao") or "",
            data=data,
            horario=horario,
        )
        return JsonResponse(compromisso_para_dict(compromisso), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def compromisso_detalhe(request, id):
    try:
        compromisso = Compromisso.objects.get(id=id)
    except Compromisso.DoesNotExist:
        return JsonResponse({"erro": "Compromisso não encontrado."}, status=404)

    if request.method == "GET":
        return JsonResponse(compromisso_para_dict(compromisso))

    if request.method == "PUT":
        dados = ler_json(request)
        if dados is None:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        if "titulo" in dados:
            if not dados["titulo"]:
                return JsonResponse(
                    {"erro": "O campo titulo não pode ser vazio."}, status=400
                )
            compromisso.titulo = dados["titulo"]

        if "descricao" in dados:
            compromisso.descricao = dados["descricao"] or ""

        if "data" in dados:
            data = converter_data(dados["data"])
            if data is None:
                return JsonResponse(
                    {"erro": "Data inválida. Use o formato AAAA-MM-DD."}, status=400
                )
            compromisso.data = data

        if "horario" in dados:
            horario = converter_horario(dados["horario"])
            if horario is None:
                return JsonResponse(
                    {"erro": "Horário inválido. Use o formato HH:MM."}, status=400
                )
            compromisso.horario = horario

        if "concluido" in dados:
            if not isinstance(dados["concluido"], bool):
                return JsonResponse(
                    {"erro": "O campo concluido deve ser true ou false."}, status=400
                )
            compromisso.concluido = dados["concluido"]

        compromisso.save()
        return JsonResponse(compromisso_para_dict(compromisso))

    if request.method == "DELETE":
        compromisso.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "agenda/index.html")
