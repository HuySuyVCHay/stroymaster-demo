from pathlib import Path

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from site_app.models import CompanyInfo, Project, Review, Service

PHOTOS = Path(__file__).resolve().parents[2] / "demo_photos"

SERVICES = [
    ("Ремонт квартир под ключ", "bi-house-check", "От демонтажа до уборки: один договор, одна смета, один ответственный", 350000),
    ("Косметический ремонт", "bi-paint-bucket", "Покраска, обои, замена напольного покрытия и потолков за 1–2 недели", 150000),
    ("Отделка новостроек", "bi-building", "Черновая и чистовая отделка квартир в новых домах", 300000),
    ("Ремонт ванной и санузла", "bi-droplet", "Плитка, сантехника, гидроизоляция и тёплый пол", 450000),
    ("Электромонтаж", "bi-lightning-charge", "Замена проводки, щиты, розетки и освещение по нормам", 90000),
    ("Строительство домов", "bi-bricks", "Частные дома и коттеджи: фундамент, стены, кровля", None),
]

PROJECTS = [
    ("Квартира в новостройке", "living", "Самарканд, ул. Регистан", 78, "6 недель",
     "Взяли квартиру после демонтажа: выровняли стены и пол, развели электрику, сделали чистовую отделку. Материалы закупали по оптовым ценам, заказчик получал фотоотчёт каждую неделю."),
    ("Кухня-гостиная", "kitchen", "Ташкент, Юнусабад", 32, "4 недели",
     "Объединили кухню с гостиной, перенесли мойку к окну, собрали кухню на заказ и положили ламинат 33 класса."),
    ("Санузел под ключ", "bath", "Самарканд, мкр. Сочи", 6, "2 недели",
     "Гидроизоляция, крупноформатная плитка, отдельно стоящая ванна и скрытый монтаж сантехники."),
    ("Спальня в светлых тонах", "bedroom", "Самарканд, Сиаб", 16, "3 недели",
     "Утеплили наружную стену, сделали шумоизоляцию, покрасили стены и заменили окна."),
    ("Офис IT-компании", "office", "Ташкент, Мирабад", 120, "8 недель",
     "Open space в стиле лофт: оставили бетонный потолок, сделали новую электрику под 40 рабочих мест и стеклянные перегородки."),
    ("Прихожая и коридор", "hall", "Бухара, центр", 12, "10 дней",
     "Заменили проводку и щиток, выровняли стены, встроили шкаф и положили инженерную доску."),
]

REVIEWS = [
    ("Дилноза", "Сделали ремонт двухкомнатной квартиры точно в срок. Каждую неделю присылали фото, смета не выросла ни на сум. Рекомендую!", 5),
    ("Азиз", "Заказывал санузел под ключ. Плитку положили идеально ровно, сантехнику подключили аккуратно. Дали гарантию на 5 лет.", 5),
    ("Мария", "Понравилось, что всё обсуждали заранее и честно говорили, где можно сэкономить. Бригада вежливая и аккуратная.", 5),
    ("Шерзод", "Делали отделку офиса. Работали по вечерам, чтобы не мешать сотрудникам. Результатом довольны.", 4),
    ("Нигора", "Обратилась за косметическим ремонтом спальни — сделали за 12 дней, убрали за собой весь мусор.", 5),
    ("Бобур", "Электрику поменяли во всей квартире, всё по нормам, с документами. Цена адекватная.", 5),
]


class Command(BaseCommand):
    help = "Заполняет сайт демо-данными: компания, услуги, объекты, отзывы"

    def add_arguments(self, parser):
        parser.add_argument("--reset", action="store_true")

    def handle(self, *args, **options):
        if options["reset"]:
            for model in (Project, Review, Service, CompanyInfo):
                model.objects.all().delete()

        CompanyInfo.objects.update_or_create(
            pk=1,
            defaults={
                "name": "СтройМастер",
                "tagline": "Ремонт квартир, домов и офисов под ключ в Самарканде и по всему Узбекистану",
                "description": "Мы делаем ремонт с фиксированной сметой и гарантией по договору. Собственные бригады, закупка материалов по оптовым ценам и еженедельные фотоотчёты — вы всегда знаете, что происходит на объекте.",
                "phone": "+998 90 123 45 67",
                "email": "info@stroymaster.uz",
                "address": "г. Самарканд, ул. Регистан, 15",
                "work_hours": "Пн–Сб, 9:00–19:00",
                "telegram": "stroymaster_uz",
                "years": 12,
                "projects_done": 350,
                "warranty_years": 5,
            },
        )

        for i, (title, icon, short, price) in enumerate(SERVICES):
            Service.objects.update_or_create(
                title=title, defaults={"icon": icon, "short": short, "price_from": price, "order": i}
            )

        for i, (title, kind, location, area, duration, description) in enumerate(PROJECTS):
            if Project.objects.filter(title=title).exists():
                continue
            project = Project(
                title=title, location=location, area=area, duration=duration, order=i, description=description
            )
            project.image_before.save(f"{kind}_before.jpg", ContentFile((PHOTOS / f"{kind}_before.jpg").read_bytes()), save=False)
            project.image_after.save(f"{kind}_after.jpg", ContentFile((PHOTOS / f"{kind}_after.jpg").read_bytes()), save=False)
            project.save()

        for author, text, rating in REVIEWS:
            Review.objects.get_or_create(author=author, defaults={"text": text, "rating": rating})

        self.stdout.write(self.style.SUCCESS(
            f"Услуг: {Service.objects.count()}, объектов: {Project.objects.count()}, отзывов: {Review.objects.count()}"
        ))
