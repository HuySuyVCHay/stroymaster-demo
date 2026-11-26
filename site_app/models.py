from django.db import models


class CompanyInfo(models.Model):
    name = models.CharField("название компании", max_length=100)
    tagline = models.CharField("слоган", max_length=200)
    description = models.TextField("о компании")
    phone = models.CharField("телефон", max_length=30)
    email = models.EmailField("email", blank=True)
    address = models.CharField("адрес", max_length=200, blank=True)
    work_hours = models.CharField("часы работы", max_length=100, blank=True)
    telegram = models.CharField("Telegram", max_length=100, blank=True)
    instagram = models.CharField("Instagram", max_length=100, blank=True)
    years = models.PositiveSmallIntegerField("лет на рынке", default=10)
    projects_done = models.PositiveIntegerField("объектов сдано", default=100)
    warranty_years = models.PositiveSmallIntegerField("гарантия, лет", default=5)

    class Meta:
        verbose_name = "информация о компании"
        verbose_name_plural = "информация о компании"

    def __str__(self):
        return self.name


class Service(models.Model):
    title = models.CharField("название", max_length=100)
    icon = models.CharField("иконка", max_length=50, default="bi-house", help_text="имя иконки Bootstrap Icons, например bi-hammer")
    short = models.CharField("кратко", max_length=200)
    price_from = models.PositiveIntegerField("цена от, сум за м²", null=True, blank=True)
    order = models.PositiveSmallIntegerField("порядок", default=0)
    is_active = models.BooleanField("показывать", default=True)

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "услуга"
        verbose_name_plural = "услуги"

    def __str__(self):
        return self.title


class Project(models.Model):
    title = models.CharField("название объекта", max_length=150)
    location = models.CharField("город / район", max_length=100, blank=True)
    area = models.PositiveIntegerField("площадь, м²", null=True, blank=True)
    duration = models.CharField("срок работ", max_length=50, blank=True)
    description = models.TextField("описание", blank=True)
    image_before = models.ImageField("фото до", upload_to="projects/")
    image_after = models.ImageField("фото после", upload_to="projects/")
    order = models.PositiveSmallIntegerField("порядок", default=0)
    is_active = models.BooleanField("показывать", default=True)

    class Meta:
        ordering = ["order", "-id"]
        verbose_name = "объект портфолио"
        verbose_name_plural = "портфолио"

    def __str__(self):
        return self.title


class Review(models.Model):
    author = models.CharField("имя", max_length=100)
    text = models.TextField("отзыв")
    rating = models.PositiveSmallIntegerField("оценка", default=5)
    is_active = models.BooleanField("показывать", default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "отзыв"
        verbose_name_plural = "отзывы"

    def __str__(self):
        return f"{self.author}: {self.rating}★"


class Lead(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "новая"
        IN_WORK = "in_work", "в работе"
        DONE = "done", "обработана"

    name = models.CharField("имя", max_length=100)
    phone = models.CharField("телефон", max_length=30)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="услуга")
    message = models.TextField("комментарий", blank=True)
    status = models.CharField("статус", max_length=10, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField("дата", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "заявка"
        verbose_name_plural = "заявки"

    def __str__(self):
        return f"{self.name} ({self.phone})"
