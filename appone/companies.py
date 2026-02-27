from appone.models import Company, Department, Employee


def create_data():
    # department creation
    dev = Department.objects.get_or_create(name='Development')[0]
    design = Department.objects.get_or_create(name='Design')[0]
    marketing = Department.objects.get_or_create(name='Marketing')[0]

    # Django company creation
    django = Company.objects.get_or_create(name='Django')[0]

    Employee.objects.get_or_create(company=django, department=design, name='John', age=25, salary=3250.20)
    Employee.objects.get_or_create(company=django, department=dev, name='Alice', age=33, salary=4400.00)

    # Pear company creation
    pear = Company.objects.get_or_create(name='Pear')[0]

    Employee.objects.get_or_create(company=pear, department=marketing, name='Jake', age=46, salary=8000.00)
    Employee.objects.get_or_create(company=pear, department=dev, name='Sarah', age=21, salary=2800.00)

    print("Données créées avec succès !")