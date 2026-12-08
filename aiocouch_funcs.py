"""مولّد تلقائياً — مكتبة aiocouch لـ APL.

مكتبة aiocouch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiocouch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOCOUCH_FUNCS = {
    "يوكاوتش_اتاتشمينت_اتاتشمينت": "aiocouch.attachment.Attachment",
    "يوكاوتش_اتاتشمينت_اتاتشمينت_احذف": "aiocouch.attachment.Attachment.delete",
    "يوكاوتش_اتاتشمينت_اتاتشمينت_ساف": "aiocouch.attachment.Attachment.save",
    "يوكاوتش_اتاتشمينت_اتاتشمينت_فيتش": "aiocouch.attachment.Attachment.fetch",
    "يوكاوتش_اتاتشمينت_اتاتشمينت_يكسيستس": "aiocouch.attachment.Attachment.exists",
    "يوكاوتش_استثناء_باد_ريكويست_خطأ": "aiocouch.exception.BadRequestError",
    "يوكاوتش_استثناء_بريكونديتيون_فيليد_خطأ": "aiocouch.exception.PreconditionFailedError",
    "يوكاوتش_استثناء_جينيراتور_ريسيس": "aiocouch.exception.generator_raises",
    "يوكاوتش_استثناء_ريس_فور_يندبوينت": "aiocouch.exception.raise_for_endpoint",
    "يوكاوتش_استثناء_ريسيس": "aiocouch.exception.raises",
    "يوكاوتش_استثناء_ريموت_ريسبونس_خطأ": "aiocouch.exception.RemoteResponseError",
    "يوكاوتش_استثناء_فوربيدين_خطأ": "aiocouch.exception.ForbiddenError",
    "يوكاوتش_استثناء_كونفليكت_خطأ": "aiocouch.exception.ConflictError",
    "يوكاوتش_استثناء_نوت_فاوند_خطأ": "aiocouch.exception.NotFoundError",
    "يوكاوتش_استثناء_وناوثوريزيد_خطأ": "aiocouch.exception.UnauthorizedError",
    "يوكاوتش_استثناء_ونسوبورتيد_ميديا_نوع_خطأ": "aiocouch.exception.UnsupportedMediaTypeError",
    "يوكاوتش_استثناء_يكسبيكتاتيون_فيليد_خطأ": "aiocouch.exception.ExpectationFailedError",
    "يوكاوتش_استثناء_يندبوينت": "aiocouch.exception.Endpoint",
    "يوكاوتش_بولك_بولك_إنشاء_وبيراتيون": "aiocouch.bulk.BulkCreateOperation",
    "يوكاوتش_بولك_بولك_حدّث_وبيراتيون": "aiocouch.bulk.BulkUpdateOperation",
    "يوكاوتش_بولك_بولك_وبيراتيون": "aiocouch.bulk.BulkOperation",
    "يوكاوتش_بولك_بولك_وبيراتيون_ألحق": "aiocouch.bulk.BulkOperation.append",
    "يوكاوتش_بولك_بولك_وبيراتيون_إنشاء": "aiocouch.bulk.BulkOperation.create",
    "يوكاوتش_بولك_بولك_وبيراتيون_حدّث": "aiocouch.bulk.BulkOperation.update",
    "يوكاوتش_داتاباس_داتاباس": "aiocouch.database.Database",
    "يوكاوتش_داتاباس_داتاباس_إنشاء": "aiocouch.database.Database.create",
    "يوكاوتش_داتاباس_داتاباس_إنشاء_دوكس": "aiocouch.database.Database.create_docs",
    "يوكاوتش_داتاباس_داتاباس_احذف": "aiocouch.database.Database.delete",
    "يوكاوتش_داتاباس_داتاباس_اكيس": "aiocouch.database.Database.akeys",
    "يوكاوتش_داتاباس_داتاباس_تشانجيس": "aiocouch.database.Database.changes",
    "يوكاوتش_داتاباس_داتاباس_جد": "aiocouch.database.Database.find",
    "يوكاوتش_داتاباس_داتاباس_جلب": "aiocouch.database.Database.get",
    "يوكاوتش_داتاباس_داتاباس_حدّث_دوكس": "aiocouch.database.Database.update_docs",
    "يوكاوتش_داتاباس_داتاباس_دوكس": "aiocouch.database.Database.docs",
    "يوكاوتش_داتاباس_داتاباس_ديسيجن_دوك": "aiocouch.database.Database.design_doc",
    "يوكاوتش_داتاباس_داتاباس_سيكوريتي": "aiocouch.database.Database.security",
    "يوكاوتش_داتاباس_داتاباس_عرض": "aiocouch.database.Database.view",
    "يوكاوتش_داتاباس_داتاباس_فهرس": "aiocouch.database.Database.index",
    "يوكاوتش_داتاباس_داتاباس_قيم": "aiocouch.database.Database.values",
    "يوكاوتش_داتاباس_داتاباس_معلومات": "aiocouch.database.Database.info",
    "يوكاوتش_دوكومينت_دوكومينت": "aiocouch.document.Document",
    "يوكاوتش_دوكومينت_دوكومينت_اتاتشمينت": "aiocouch.document.Document.attachment",
    "يوكاوتش_دوكومينت_دوكومينت_احذف": "aiocouch.document.Document.delete",
    "يوكاوتش_دوكومينت_دوكومينت_انسخ": "aiocouch.document.Document.copy",
    "يوكاوتش_دوكومينت_دوكومينت_جلب": "aiocouch.document.Document.get",
    "يوكاوتش_دوكومينت_دوكومينت_حدّث": "aiocouch.document.Document.update",
    "يوكاوتش_دوكومينت_دوكومينت_ريفس": "aiocouch.document.Document.revs",
    "يوكاوتش_دوكومينت_دوكومينت_ساف": "aiocouch.document.Document.save",
    "يوكاوتش_دوكومينت_دوكومينت_ضبط_افتراضي": "aiocouch.document.Document.setdefault",
    "يوكاوتش_دوكومينت_دوكومينت_عناصر": "aiocouch.document.Document.items",
    "يوكاوتش_دوكومينت_دوكومينت_فيتش": "aiocouch.document.Document.fetch",
    "يوكاوتش_دوكومينت_دوكومينت_فيتش_معلومات": "aiocouch.document.Document.fetch_info",
    "يوكاوتش_دوكومينت_دوكومينت_قيم": "aiocouch.document.Document.values",
    "يوكاوتش_دوكومينت_دوكومينت_كونفليكتس": "aiocouch.document.Document.conflicts",
    "يوكاوتش_دوكومينت_دوكومينت_معلومات": "aiocouch.document.Document.info",
    "يوكاوتش_دوكومينت_دوكومينت_مفاتيح": "aiocouch.document.Document.keys",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت": "aiocouch.document.SecurityDocument",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_أضف_ادمين": "aiocouch.document.SecurityDocument.add_admin",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_أضف_ادمين_رول": "aiocouch.document.SecurityDocument.add_admin_role",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_أضف_ميمبير": "aiocouch.document.SecurityDocument.add_member",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_أضف_ميمبير_رول": "aiocouch.document.SecurityDocument.add_member_role",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_احذف_ادمين": "aiocouch.document.SecurityDocument.remove_admin",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_احذف_ادمين_رول": "aiocouch.document.SecurityDocument.remove_admin_role",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_احذف_ميمبير": "aiocouch.document.SecurityDocument.remove_member",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_احذف_ميمبير_رول": "aiocouch.document.SecurityDocument.remove_member_role",
    "يوكاوتش_دوكومينت_سيكوريتي_دوكومينت_ساف": "aiocouch.document.SecurityDocument.save",
    "يوكاوتش_ديسيجن_دوكومينت_ديسيجن_دوكومينت": "aiocouch.design_document.DesignDocument",
    "يوكاوتش_ديسيجن_دوكومينت_ديسيجن_دوكومينت_إنشاء_عرض": "aiocouch.design_document.DesignDocument.create_view",
    "يوكاوتش_ديسيجن_دوكومينت_ديسيجن_دوكومينت_عرض": "aiocouch.design_document.DesignDocument.view",
    "يوكاوتش_ريكويست_جد_ريكويست": "aiocouch.request.FindRequest",
    "يوكاوتش_ريكويست_جد_ريكويست_مقطع": "aiocouch.request.FindRequestChunk",
    "يوكاوتش_ريموت_HTTP_ريسبونس": "aiocouch.remote.HTTPResponse",
    "يوكاوتش_ريموت_ريموت_اتاتشمينت": "aiocouch.remote.RemoteAttachment",
    "يوكاوتش_ريموت_ريموت_داتاباس": "aiocouch.remote.RemoteDatabase",
    "يوكاوتش_ريموت_ريموت_دوكومينت": "aiocouch.remote.RemoteDocument",
    "يوكاوتش_ريموت_ريموت_سيرفير": "aiocouch.remote.RemoteServer",
    "يوكاوتش_ريموت_ريموت_سيرفير_أغلق": "aiocouch.remote.RemoteServer.close",
    "يوكاوتش_ريموت_ريموت_عرض": "aiocouch.remote.RemoteView",
    "يوكاوتش_عرض_عرض": "aiocouch.view.View",
    "يوكاوتش_عرض_عرض_افالويس": "aiocouch.view.View.avalues",
    "يوكاوتش_عرض_عرض_اكيس": "aiocouch.view.View.akeys",
    "يوكاوتش_عرض_عرض_بوست": "aiocouch.view.View.post",
    "يوكاوتش_عرض_عرض_جلب": "aiocouch.view.View.get",
    "يوكاوتش_عرض_عرض_دوكس": "aiocouch.view.View.docs",
    "يوكاوتش_عرض_عرض_ريسبونس": "aiocouch.view.ViewResponse",
    "يوكاوتش_عرض_عرض_ريسبونس_دوكس": "aiocouch.view.ViewResponse.docs",
    "يوكاوتش_عرض_عرض_ريسبونس_عناصر": "aiocouch.view.ViewResponse.items",
    "يوكاوتش_عرض_عرض_ريسبونس_قيم": "aiocouch.view.ViewResponse.values",
    "يوكاوتش_عرض_عرض_ريسبونس_مفاتيح": "aiocouch.view.ViewResponse.keys",
    "يوكاوتش_عرض_عرض_يتيمس": "aiocouch.view.View.aitems",
    "يوكاوتش_عرض_عرض_يدس": "aiocouch.view.View.ids",
    "يوكاوتش_عرض_كل_دوكس_عرض": "aiocouch.view.AllDocsView",
    "يوكاوتش_كاوتشدب_كاوتش_DB": "aiocouch.couchdb.CouchDB",
    "يوكاوتش_كاوتشدب_كاوتش_DB_أغلق": "aiocouch.couchdb.CouchDB.close",
    "يوكاوتش_كاوتشدب_كاوتش_DB_إنشاء": "aiocouch.couchdb.CouchDB.create",
    "يوكاوتش_كاوتشدب_كاوتش_DB_تشيك_كريدينتيالس": "aiocouch.couchdb.CouchDB.check_credentials",
    "يوكاوتش_كاوتشدب_كاوتش_DB_معلومات": "aiocouch.couchdb.CouchDB.info",
    "يوكاوتش_كاوتشدب_كاوتش_DB_مفاتيح": "aiocouch.couchdb.CouchDB.keys",
    "يوكاوتش_يفينت_أساس_تشانج_يفينت": "aiocouch.event.BaseChangeEvent",
    "يوكاوتش_يفينت_تشانجيد_يفينت": "aiocouch.event.ChangedEvent",
    "يوكاوتش_يفينت_تشانجيد_يفينت_دوك": "aiocouch.event.ChangedEvent.doc",
    "يوكاوتش_يفينت_ديليتيد_يفينت": "aiocouch.event.DeletedEvent",
}

AIOCOUCH_CONSTS = {
}

IMPORT_MODULES = ['aiocouch', 'aiocouch.attachment', 'aiocouch.bulk', 'aiocouch.couchdb', 'aiocouch.database', 'aiocouch.design_document', 'aiocouch.document', 'aiocouch.event', 'aiocouch.exception', 'aiocouch.remote', 'aiocouch.request', 'aiocouch.view']
IMPORT_CHECK = r"(?<![\w.])(?:aiocouch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOCOUCH_HELP = [
    "# aiocouch - مكتبة aiocouch للغة APL",
]

_AIOCOUCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiocouch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOCOUCH_CONSTS:
        return AIOCOUCH_CONSTS[word]
    if word in AIOCOUCH_FUNCS:
        return AIOCOUCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOCOUCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOCOUCH_TOKEN.sub(_aiocouch_replace, text)
