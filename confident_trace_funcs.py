"""مولّد تلقائياً — مكتبة confident_trace لـ APL.

مكتبة confident_trace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية confident_trace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIDENT_TRACE_FUNCS = {
    "كونفيدينت_تراك_ينتيجراتيونس_اجنو_ينسترومينتاتيون_ديسكريب": "confident_trace.integrations.agno.instrumentation.describe",
    "كونفيدينت_تراك_ينتيجراتيونس_اجنو_ينسترومينتاتيون_ريسبونس": "confident_trace.integrations.agno.instrumentation.response",
    "كونفيدينت_تراك_ينتيجراتيونس_اجنو_ينسترومينتاتيون_ريكويست": "confident_trace.integrations.agno.instrumentation.request",
    "كونفيدينت_تراك_ينتيجراتيونس_اجنو_ينسترومينتاتيون_فينيش_تول": "confident_trace.integrations.agno.instrumentation.finish_tool",
    "كونفيدينت_تراك_ينتيجراتيونس_اجنو_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.agno.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_اجينتكور_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.agentcore.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ستريمينج_اسينك_تدفق": "confident_trace.integrations.anthropic.streaming.AsyncStream",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ستريمينج_اسينك_تدفق_جلب_فينال_ميساج": "confident_trace.integrations.anthropic.streaming.AsyncStream.get_final_message",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ستريمينج_اكومولاتور": "confident_trace.integrations.anthropic.streaming.Accumulator",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ستريمينج_تدفق": "confident_trace.integrations.anthropic.streaming.Stream",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ستريمينج_تدفق_جلب_فينال_ميساج": "confident_trace.integrations.anthropic.streaming.Stream.get_final_message",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ستريمينج_ماناجير": "confident_trace.integrations.anthropic.streaming.Manager",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_يكستراكتيون_أجزاء": "confident_trace.integrations.anthropic.extraction.parts",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_يكستراكتيون_ريسبونس": "confident_trace.integrations.anthropic.extraction.response",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_يكستراكتيون_ريكويست": "confident_trace.integrations.anthropic.extraction.request",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_يكستراكتيون_فينيش_ريسون": "confident_trace.integrations.anthropic.extraction.finish_reason",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_يكستراكتيون_كونيكتيون": "confident_trace.integrations.anthropic.extraction.connection",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_يكستراكتيون_ميديا_جزء": "confident_trace.integrations.anthropic.extraction.media_part",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_يكستراكتيون_ميساجيس": "confident_trace.integrations.anthropic.extraction.messages",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ينسترومينتاتيون_بداية": "confident_trace.integrations.anthropic.instrumentation.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ينسترومينتاتيون_فينيش": "confident_trace.integrations.anthropic.instrumentation.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_انثروبيك_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.anthropic.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_بورتكي_ينسترومينتاتيون_اكومولاتور": "confident_trace.integrations.portkey.instrumentation.Accumulator",
    "كونفيدينت_تراك_ينتيجراتيونس_بورتكي_ينسترومينتاتيون_بداية": "confident_trace.integrations.portkey.instrumentation.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_بورتكي_ينسترومينتاتيون_ريسبونس": "confident_trace.integrations.portkey.instrumentation.response",
    "كونفيدينت_تراك_ينتيجراتيونس_بورتكي_ينسترومينتاتيون_فينيش": "confident_trace.integrations.portkey.instrumentation.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_بورتكي_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.portkey.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_تيست_كاس_ريميمبير_تيست_كاس": "confident_trace.integrations.pipecat.test_case.remember_test_case",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_تيست_كاس_لينك_تيست_كاس": "confident_trace.integrations.pipecat.test_case.link_test_case",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_اتاتش_ريكوردير": "confident_trace.integrations.pipecat.recording.attach_recorder",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_استدعاء_ريكوردير": "confident_trace.integrations.pipecat.recording.CallRecorder",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_استدعاء_ريكوردير_اكتب": "confident_trace.integrations.pipecat.recording.CallRecorder.write",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_استدعاء_ريكوردير_بدء": "confident_trace.integrations.pipecat.recording.CallRecorder.start",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_استدعاء_ريكوردير_فينيش": "confident_trace.integrations.pipecat.recording.CallRecorder.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_ريكوردينج_ستارتيد": "confident_trace.integrations.pipecat.recording.recording_started",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_كونفيرساتيون_تراك_ويد": "confident_trace.integrations.pipecat.recording.conversation_trace_uuid",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_وبلود_ريكوردينج": "confident_trace.integrations.pipecat.recording.upload_recording",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.pipecat.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدانتيك_ي_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.pydantic_ai.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_ستريمينج_اكومولاتور": "confident_trace.integrations.bedrock.streaming.Accumulator",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_ستريمينج_يفينت_تدفق": "confident_trace.integrations.bedrock.streaming.EventStream",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_ستريمينج_يفينت_تدفق_أغلق": "confident_trace.integrations.bedrock.streaming.EventStream.close",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_يكستراكتيون_أجزاء": "confident_trace.integrations.bedrock.extraction.parts",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_يكستراكتيون_ريسبونس": "confident_trace.integrations.bedrock.extraction.response",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_يكستراكتيون_ريكويست": "confident_trace.integrations.bedrock.extraction.request",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_يكستراكتيون_فينيش_ريسون": "confident_trace.integrations.bedrock.extraction.finish_reason",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_يكستراكتيون_ميساجيس": "confident_trace.integrations.bedrock.extraction.messages",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_يكستراكتيون_وساج": "confident_trace.integrations.bedrock.extraction.usage",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_ينسترومينتاتيون_بداية": "confident_trace.integrations.bedrock.instrumentation.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_ينسترومينتاتيون_غلاف": "confident_trace.integrations.bedrock.instrumentation.wrapper",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدروك_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.bedrock.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_ادك_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.google_adk.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_ستريمينج_اكومولاتور": "confident_trace.integrations.google_genai.streaming.Accumulator",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_وبسيرفاتيون_ديفيريد_وبيراتيون": "confident_trace.integrations.google_genai.observation.DeferredOperation",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_وبسيرفاتيون_ديفيريد_وبيراتيون_اكتيف": "confident_trace.integrations.google_genai.observation.DeferredOperation.active",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_وبسيرفاتيون_ديفيريد_وبيراتيون_ريسولف": "confident_trace.integrations.google_genai.observation.DeferredOperation.resolve",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_وبسيرفاتيون_ديفيريد_وبيراتيون_نهاية": "confident_trace.integrations.google_genai.observation.DeferredOperation.end",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_وبسيرفاتيون_ديفيريد_وبيراتيون_وبسيرف": "confident_trace.integrations.google_genai.observation.DeferredOperation.observe",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_يكستراكتيون_أجزاء": "confident_trace.integrations.google_genai.extraction.parts",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_يكستراكتيون_جوجل_ميساجيس": "confident_trace.integrations.google_genai.extraction.google_messages",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_يكستراكتيون_ريسبونس": "confident_trace.integrations.google_genai.extraction.response",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_يكستراكتيون_ريكويست": "confident_trace.integrations.google_genai.extraction.request",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_يكستراكتيون_فينيش_ريسون": "confident_trace.integrations.google_genai.extraction.finish_reason",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_يكستراكتيون_كونيكتيون": "confident_trace.integrations.google_genai.extraction.connection",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_يكستراكتيون_ميساجيس": "confident_trace.integrations.google_genai.extraction.messages",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_ينسترومينتاتيون_بداية": "confident_trace.integrations.google_genai.instrumentation.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_ينسترومينتاتيون_بداية_وبسيرفيد": "confident_trace.integrations.google_genai.instrumentation.begin_observed",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_ينسترومينتاتيون_فينيش": "confident_trace.integrations.google_genai.instrumentation.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.google_genai.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_ينسترومينتاتيون_ينسترومينتور_اكتيف": "confident_trace.integrations.google_genai.instrumentation.instrumentor_active",
    "كونفيدينت_تراك_ينتيجراتيونس_ريجيستري_ينسترومينت": "confident_trace.integrations.registry.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_ستراندس_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.strands.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_سمولاجينتس_ينسترومينتاتيون_ديسكريب": "confident_trace.integrations.smolagents.instrumentation.describe",
    "كونفيدينت_تراك_ينتيجراتيونس_سمولاجينتس_ينسترومينتاتيون_ريسبونس": "confident_trace.integrations.smolagents.instrumentation.response",
    "كونفيدينت_تراك_ينتيجراتيونس_سمولاجينتس_ينسترومينتاتيون_ريكويست": "confident_trace.integrations.smolagents.instrumentation.request",
    "كونفيدينت_تراك_ينتيجراتيونس_سمولاجينتس_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.smolagents.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكستراكتيون_تول_يدينتيتي": "confident_trace.integrations.crewai.extraction.tool_identity",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكستراكتيون_ديسكريب": "confident_trace.integrations.crewai.extraction.describe",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكستراكتيون_ريسبونس": "confident_trace.integrations.crewai.extraction.response",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكستراكتيون_ريكويست": "confident_trace.integrations.crewai.extraction.request",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكستراكتيون_نص": "confident_trace.integrations.crewai.extraction.text",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_استدعاء_كونتيكست": "confident_trace.integrations.crewai.execution.call_context",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_باراميتيرس": "confident_trace.integrations.crewai.execution.parameters",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_تول_فيلور": "confident_trace.integrations.crewai.execution.tool_failure",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_حالة": "confident_trace.integrations.crewai.execution.State",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_حالة_أغلق": "confident_trace.integrations.crewai.execution.State.close",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_حالة_بداية": "confident_trace.integrations.crewai.execution.State.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_حالة_فينيش": "confident_trace.integrations.crewai.execution.State.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_حالة_ينابليد": "confident_trace.integrations.crewai.execution.State.enabled",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_سكوب": "confident_trace.integrations.crewai.execution.scope",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_يكسيكوتيون_يكسيكوتيون_غلاف": "confident_trace.integrations.crewai.execution.execution_wrapper",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_ينسترومينتاتيون_باتش": "confident_trace.integrations.crewai.instrumentation.patch",
    "كونفيدينت_تراك_ينتيجراتيونس_كريوي_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.crewai.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_كلاود_اجينت_سدك_ينسترومينتاتيون_كونفيجوريد_خيارات": "confident_trace.integrations.claude_agent_sdk.instrumentation.configured_options",
    "كونفيدينت_تراك_ينتيجراتيونس_كلاود_اجينت_سدك_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.claude_agent_sdk.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_بريدج": "confident_trace.integrations.llamaindex.bridge.Bridge",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_بريدج_أغلق": "confident_trace.integrations.llamaindex.bridge.Bridge.close",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_بريدج_بعد_فورك": "confident_trace.integrations.llamaindex.bridge.Bridge.after_fork",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_بريدج_بيند": "confident_trace.integrations.llamaindex.bridge.Bridge.bind",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_بريدج_يكسيت": "confident_trace.integrations.llamaindex.bridge.Bridge.exit",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_بريدج_يكسيكوت": "confident_trace.integrations.llamaindex.bridge.Bridge.execute",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_بريدج_ينتير": "confident_trace.integrations.llamaindex.bridge.Bridge.enter",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير": "confident_trace.integrations.llamaindex.bridge.Handler",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_أغلق": "confident_trace.integrations.llamaindex.bridge.Handler.close",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_بريبار_إلى_أسقط_سبان": "confident_trace.integrations.llamaindex.bridge.Handler.prepare_to_drop_span",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_بريبار_إلى_يكسيت_سبان": "confident_trace.integrations.llamaindex.bridge.Handler.prepare_to_exit_span",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_جديد_سبان": "confident_trace.integrations.llamaindex.bridge.Handler.new_span",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_سبان_أسقط": "confident_trace.integrations.llamaindex.bridge.Handler.span_drop",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_سبان_يكسيت": "confident_trace.integrations.llamaindex.bridge.Handler.span_exit",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_سبان_ينتير": "confident_trace.integrations.llamaindex.bridge.Handler.span_enter",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_بريدج_هاندلير_موديل_بوست_ينيت": "confident_trace.integrations.llamaindex.bridge.Handler.model_post_init",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_يكستراكتيون_بيانات": "confident_trace.integrations.llamaindex.extraction.data",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_يكستراكتيون_ديسكريب": "confident_trace.integrations.llamaindex.extraction.describe",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_يكستراكتيون_ريسبونس": "confident_trace.integrations.llamaindex.extraction.response",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_يكستراكتيون_ريكويست": "confident_trace.integrations.llamaindex.extraction.request",
    "كونفيدينت_تراك_ينتيجراتيونس_لامينديكس_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.llamaindex.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج": "confident_trace.integrations.langchain.callback.Bridge",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_أغلق": "confident_trace.integrations.langchain.callback.Bridge.close",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_بدء": "confident_trace.integrations.langchain.callback.Bridge.start",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_تشات_موديل_بدء": "confident_trace.integrations.langchain.callback.Bridge.on_chat_model_start",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_تول_بدء": "confident_trace.integrations.langchain.callback.Bridge.on_tool_start",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_تول_خطأ": "confident_trace.integrations.langchain.callback.Bridge.on_tool_error",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_تول_نهاية": "confident_trace.integrations.langchain.callback.Bridge.on_tool_end",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_ريتريفير_بدء": "confident_trace.integrations.langchain.callback.Bridge.on_retriever_start",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_ريتريفير_خطأ": "confident_trace.integrations.langchain.callback.Bridge.on_retriever_error",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_ريتريفير_نهاية": "confident_trace.integrations.langchain.callback.Bridge.on_retriever_end",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_سلسلة_بدء": "confident_trace.integrations.langchain.callback.Bridge.on_chain_start",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_سلسلة_خطأ": "confident_trace.integrations.langchain.callback.Bridge.on_chain_error",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_سلسلة_نهاية": "confident_trace.integrations.langchain.callback.Bridge.on_chain_end",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_لم_بدء": "confident_trace.integrations.langchain.callback.Bridge.on_llm_start",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_لم_جديد_توكين": "confident_trace.integrations.langchain.callback.Bridge.on_llm_new_token",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_لم_خطأ": "confident_trace.integrations.langchain.callback.Bridge.on_llm_error",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_عند_لم_نهاية": "confident_trace.integrations.langchain.callback.Bridge.on_llm_end",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_فينيش": "confident_trace.integrations.langchain.callback.Bridge.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_لوكوب": "confident_trace.integrations.langchain.callback.Bridge.lookup",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_بريدج_ينابليد": "confident_trace.integrations.langchain.callback.Bridge.enabled",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_شغّل": "confident_trace.integrations.langchain.callback.Run",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_اسم": "confident_trace.integrations.langchain.extraction.name",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_جينيريك": "confident_trace.integrations.langchain.extraction.generic",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_ريسبونس": "confident_trace.integrations.langchain.extraction.response",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_ريكويست": "confident_trace.integrations.langchain.extraction.request",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_فيلدس": "confident_trace.integrations.langchain.extraction.fields",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_مابينج": "confident_trace.integrations.langchain.extraction.mapping",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_ميساجيس": "confident_trace.integrations.langchain.extraction.messages",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكستراكتيون_ينتيروبتس": "confident_trace.integrations.langchain.extraction.interrupts",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_إعداد_غلاف": "confident_trace.integrations.langchain.execution.config_wrapper",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_اسينك_مكرر": "confident_trace.integrations.langchain.execution.AsyncIterator",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_اسينك_مكرر_اثرو": "confident_trace.integrations.langchain.execution.AsyncIterator.athrow",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_اسينك_مكرر_اسيند": "confident_trace.integrations.langchain.execution.AsyncIterator.asend",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_اسينك_مكرر_اكلوس": "confident_trace.integrations.langchain.execution.AsyncIterator.aclose",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_اسينك_مكرر_دريف": "confident_trace.integrations.langchain.execution.AsyncIterator.drive",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_بيند": "confident_trace.integrations.langchain.execution.bind",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_شغّل_كونتيكست": "confident_trace.integrations.langchain.execution.run_context",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_فرام": "confident_trace.integrations.langchain.execution.Frame",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_فرام_اكتيف": "confident_trace.integrations.langchain.execution.Frame.active",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_فرام_غلاف": "confident_trace.integrations.langchain.execution.frame_wrapper",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_فرام_فينيش": "confident_trace.integrations.langchain.execution.Frame.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_مكرر": "confident_trace.integrations.langchain.execution.Iterator",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_مكرر_أغلق": "confident_trace.integrations.langchain.execution.Iterator.close",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_مكرر_ثرو": "confident_trace.integrations.langchain.execution.Iterator.throw",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_مكرر_دريف": "confident_trace.integrations.langchain.execution.Iterator.drive",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_مكرر_سيند": "confident_trace.integrations.langchain.execution.Iterator.send",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_موديل_غلاف": "confident_trace.integrations.langchain.execution.model_wrapper",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_يكسيكوتيون_ونير": "confident_trace.integrations.langchain.execution.owner",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_ينسترومينتاتيون_باتش": "confident_trace.integrations.langchain.instrumentation.patch",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.langchain.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_ليتيلم_ينسترومينتاتيون_اكومولاتور": "confident_trace.integrations.litellm.instrumentation.Accumulator",
    "كونفيدينت_تراك_ينتيجراتيونس_ليتيلم_ينسترومينتاتيون_بداية": "confident_trace.integrations.litellm.instrumentation.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_ليتيلم_ينسترومينتاتيون_ريسبونس": "confident_trace.integrations.litellm.instrumentation.response",
    "كونفيدينت_تراك_ينتيجراتيونس_ليتيلم_ينسترومينتاتيون_فينيش": "confident_trace.integrations.litellm.instrumentation.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_ليتيلم_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.litellm.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_ليفيكيت_ريكوردينج_ريجيستير_ريكوردينج_وبلود": "confident_trace.integrations.livekit.recording.register_recording_upload",
    "كونفيدينت_تراك_ينتيجراتيونس_ليفيكيت_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.livekit.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_ميكروسوفت_اجينت_فراميورك_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.microsoft_agent_framework.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_وبينراوتير_ينسترومينتاتيون_اكومولاتور": "confident_trace.integrations.openrouter.instrumentation.Accumulator",
    "كونفيدينت_تراك_ينتيجراتيونس_وبينراوتير_ينسترومينتاتيون_بداية": "confident_trace.integrations.openrouter.instrumentation.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_وبينراوتير_ينسترومينتاتيون_ريسبونس": "confident_trace.integrations.openrouter.instrumentation.response",
    "كونفيدينت_تراك_ينتيجراتيونس_وبينراوتير_ينسترومينتاتيون_فينيش": "confident_trace.integrations.openrouter.instrumentation.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_وبينراوتير_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.openrouter.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_وبيني_اجينتس_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.openai_agents.instrumentation.instrument",
    "كونفيدينت_تراك_ينتيجراتيونس_وبيني_ينسترومينتاتيون_بداية": "confident_trace.integrations.openai.instrumentation.begin",
    "كونفيدينت_تراك_ينتيجراتيونس_وبيني_ينسترومينتاتيون_فينيش": "confident_trace.integrations.openai.instrumentation.finish",
    "كونفيدينت_تراك_ينتيجراتيونس_وبيني_ينسترومينتاتيون_ينسترومينت": "confident_trace.integrations.openai.instrumentation.instrument",
}

CONFIDENT_TRACE_CONSTS = {
    "كونفيدينت_تراك_ينتيجراتيونس_بورتكي_ينسترومينتاتيون_SPAN_TYPE": "confident_trace.integrations.portkey.instrumentation.SPAN_TYPE",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_تيست_كاس_TEST_CASE_ID_BODY_KEY": "confident_trace.integrations.pipecat.test_case.TEST_CASE_ID_BODY_KEY",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ريكوردينج_MAX_ريكوردينج_BYTES": "confident_trace.integrations.pipecat.recording.MAX_RECORDING_BYTES",
    "كونفيدينت_تراك_ينتيجراتيونس_بيبيكات_ينسترومينتاتيون_ينفيرينك_SCOPE": "confident_trace.integrations.pipecat.instrumentation.INFERENCE_SCOPE",
    "كونفيدينت_تراك_ينتيجراتيونس_بيدانتيك_ي_ينسترومينتاتيون_SCOPE_NAME": "confident_trace.integrations.pydantic_ai.instrumentation.SCOPE_NAME",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_ادك_ينسترومينتاتيون_SCOPE_NAME": "confident_trace.integrations.google_adk.instrumentation.SCOPE_NAME",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_ادك_ينسترومينتاتيون_SPAN_ONLY": "confident_trace.integrations.google_adk.instrumentation.SPAN_ONLY",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_ادك_ينسترومينتاتيون_كابتور_ميساج_كونتينت": "confident_trace.integrations.google_adk.instrumentation.CAPTURE_MESSAGE_CONTENT",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_ادك_ينسترومينتاتيون_ليجاسي_كونتينت_IN_SPANS": "confident_trace.integrations.google_adk.instrumentation.LEGACY_CONTENT_IN_SPANS",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_وبسيرفاتيون_وبسيرفير": "confident_trace.integrations.google_genai.observation.OBSERVER",
    "كونفيدينت_تراك_ينتيجراتيونس_جوجل_جيني_ينسترومينتاتيون_ينسترومينتاتيون_مودول": "confident_trace.integrations.google_genai.instrumentation.INSTRUMENTATION_MODULE",
    "كونفيدينت_تراك_ينتيجراتيونس_ستراندس_ينسترومينتاتيون_SCOPE_NAME": "confident_trace.integrations.strands.instrumentation.SCOPE_NAME",
    "كونفيدينت_تراك_ينتيجراتيونس_لانجتشين_رد_نداء_SPAN_TYPE": "confident_trace.integrations.langchain.callback.SPAN_TYPE",
    "كونفيدينت_تراك_ينتيجراتيونس_ليتيلم_ينسترومينتاتيون_SPAN_TYPE": "confident_trace.integrations.litellm.instrumentation.SPAN_TYPE",
    "كونفيدينت_تراك_ينتيجراتيونس_ليفيكيت_ريكوردينج_ALLOW_PII_ENV_VAR": "confident_trace.integrations.livekit.recording.ALLOW_PII_ENV_VAR",
    "كونفيدينت_تراك_ينتيجراتيونس_ليفيكيت_ريكوردينج_MAX_ريكوردينج_BYTES": "confident_trace.integrations.livekit.recording.MAX_RECORDING_BYTES",
    "كونفيدينت_تراك_ينتيجراتيونس_ليفيكيت_ينسترومينتاتيون_SCOPE_NAME": "confident_trace.integrations.livekit.instrumentation.SCOPE_NAME",
    "كونفيدينت_تراك_ينتيجراتيونس_ميكروسوفت_اجينت_فراميورك_ينسترومينتاتيون_SCOPE_NAME": "confident_trace.integrations.microsoft_agent_framework.instrumentation.SCOPE_NAME",
    "كونفيدينت_تراك_ينتيجراتيونس_وبينراوتير_ينسترومينتاتيون_SPAN_TYPE": "confident_trace.integrations.openrouter.instrumentation.SPAN_TYPE",
    "كونفيدينت_تراك_ينتيجراتيونس_وبيني_اجينتس_ينسترومينتاتيون_SCOPE_NAME": "confident_trace.integrations.openai_agents.instrumentation.SCOPE_NAME",
}

IMPORT_MODULES = ['confident_trace', 'confident_trace.integrations.agentcore.instrumentation', 'confident_trace.integrations.agno.instrumentation', 'confident_trace.integrations.anthropic.extraction', 'confident_trace.integrations.anthropic.instrumentation', 'confident_trace.integrations.anthropic.streaming', 'confident_trace.integrations.bedrock.extraction', 'confident_trace.integrations.bedrock.instrumentation', 'confident_trace.integrations.bedrock.streaming', 'confident_trace.integrations.claude_agent_sdk.instrumentation', 'confident_trace.integrations.crewai.execution', 'confident_trace.integrations.crewai.extraction', 'confident_trace.integrations.crewai.instrumentation', 'confident_trace.integrations.google_adk.instrumentation', 'confident_trace.integrations.google_genai.extraction', 'confident_trace.integrations.google_genai.instrumentation', 'confident_trace.integrations.google_genai.observation', 'confident_trace.integrations.google_genai.streaming', 'confident_trace.integrations.langchain.callback', 'confident_trace.integrations.langchain.execution', 'confident_trace.integrations.langchain.extraction', 'confident_trace.integrations.langchain.instrumentation', 'confident_trace.integrations.litellm.instrumentation', 'confident_trace.integrations.livekit.instrumentation', 'confident_trace.integrations.livekit.recording', 'confident_trace.integrations.llamaindex.bridge', 'confident_trace.integrations.llamaindex.extraction', 'confident_trace.integrations.llamaindex.instrumentation', 'confident_trace.integrations.microsoft_agent_framework.instrumentation', 'confident_trace.integrations.openai.instrumentation', 'confident_trace.integrations.openai_agents.instrumentation', 'confident_trace.integrations.openrouter.instrumentation', 'confident_trace.integrations.pipecat.instrumentation', 'confident_trace.integrations.pipecat.recording', 'confident_trace.integrations.pipecat.test_case', 'confident_trace.integrations.portkey.instrumentation', 'confident_trace.integrations.pydantic_ai.instrumentation', 'confident_trace.integrations.registry', 'confident_trace.integrations.smolagents.instrumentation', 'confident_trace.integrations.strands.instrumentation']
IMPORT_CHECK = r"(?<![\w.])(?:confident_trace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIDENT_TRACE_HELP = [
    "# confident_trace - مكتبة confident_trace للغة APL",
]

_CONFIDENT_TRACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _confident_trace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIDENT_TRACE_CONSTS:
        return CONFIDENT_TRACE_CONSTS[word]
    if word in CONFIDENT_TRACE_FUNCS:
        return CONFIDENT_TRACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIDENT_TRACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIDENT_TRACE_TOKEN.sub(_confident_trace_replace, text)
