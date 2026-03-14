import os
import logging
import ask_sdk_core.utils as ask_utils

from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.dispatch_components import AbstractRequestHandler
from ask_sdk_core.dispatch_components import AbstractExceptionHandler
from ask_sdk_core.handler_input import HandlerInput
from ask_sdk_model import Response

# Alterado: Importando Groq em vez de OpenAI
from groq import Groq

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Dica: É melhor colocar sua chave nas variáveis de ambiente do console da AWS/Alexa
# com o nome GROQ_API_KEY. Se não, substitua abaixo:
groq_api_key = os.environ.get("GROQ_API_KEY") or "SUA-CHAVE-GROQ-AQUI"

client = Groq(api_key=groq_api_key)

# Llama 3 70B é excelente para conversas complexas
MODEL = "llama3-70b-8192"

messages = [
    {
        "role": "system",
        "content": "Você é uma assistente muito útil integrada à Alexa. Responda de forma clara, amigável e concisa em Português do Brasil.",
    }
]

class LaunchRequestHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        speak_output = "Bem vindo ao assistente turbinado pela Groq! Qual a sua pergunta?"
        return (
            handler_input.response_builder.speak(speak_output)
            .ask(speak_output)
            .response
        )

class GptQueryIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("GptQueryIntent")(handler_input)

    def handle(self, handler_input):
        # Note: verifique se no seu interactionModel o slot chama "query" ou "question"
        query = handler_input.request_envelope.request.intent.slots["query"].value
        response = generate_groq_response(query)

        return (
            handler_input.response_builder.speak(response)
            .ask("Você pode fazer uma nova pergunta ou falar: sair.")
            .response
        )

def generate_groq_response(query):
    try:
        messages.append({"role": "user", "content": query})

        # A sintaxe da Groq é idêntica à da OpenAI, facilitando a troca
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            max_tokens=500, # Reduzi um pouco para evitar que a Alexa fale demais
            temperature=0.7
        )

        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        return reply
    except Exception as e:
        logger.error(e)
        return f"Erro ao gerar resposta na Groq: {str(e)}"

class HelpIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = "Eu uso a tecnologia da Groq para responder suas dúvidas. O que quer saber?"
        return (
            handler_input.response_builder.speak(speak_output)
            .ask(speak_output)
            .response
        )

class CancelOrStopIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.CancelIntent")(
            handler_input
        ) or ask_utils.is_intent_name("AMAZON.StopIntent")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.speak("Até logo!").response

class SessionEndedRequestHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_request_type("SessionEndedRequest")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.response

class CatchAllExceptionHandler(AbstractExceptionHandler):
    def can_handle(self, handler_input, exception):
        return True

    def handle(self, handler_input, exception):
        logger.error(exception, exc_info=True)
        speak_output = "Desculpe, tive um problema ao processar isso na Groq."
        return (
            handler_input.response_builder.speak(speak_output)
            .ask(speak_output)
            .response
        )

sb = SkillBuilder()
sb.add_request_handler(LaunchRequestHandler())
sb.add_request_handler(GptQueryIntentHandler())
sb.add_request_handler(HelpIntentHandler())
sb.add_request_handler(CancelOrStopIntentHandler())
sb.add_request_handler(SessionEndedRequestHandler())
sb.add_exception_handler(CatchAllExceptionHandler())

lambda_handler = sb.lambda_handler()