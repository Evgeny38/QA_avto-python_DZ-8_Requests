from api_yougile import apiYougile

name = "TestCompany"
users = {"многоцифров": "admin"}


api = apiYougile('https://ru.yougile.com/api-v2/')


# создание нового проекта
def test_create_project_positive():
    # количество проектов до
    projects_before = api.get_project_list()
    len_before = len(projects_before)

    # создание проекта
    project_id = api.create_project('New_Project_Test', users)

    # количество проектов после
    projects_after = api.get_project_list()
    len_after = len(projects_after)

    assert len_after - len_before == 1
    assert project_id.status_code == 201
    # удаляем созданный проект
    api.edit_project(project_id, True, 'Del_Project_Test')


# создание нового проекта с пусым названием
def test_create_project_negative_no_name():
    resp = api.create_project('', users)
    assert resp.status_code == 400


# получение проекта по id
def test_get_project_with_id_positive():
    title = 'Get_Project_Test'
    result = api.create_project(title, users)
    project_id = result.json()
    project_id = project_id['id']

    # обращаемся к проекту
    new_project = api.get_project_with_id(project_id)
    assert new_project.status_code == 200
    new_project = new_project.json()
    assert new_project['title'] == title
    assert new_project['users'] == users

    # удаляем созданный проект
    api.edit_project(project_id, True, 'Del_Project_Test')


# получение проекта с несуществующим id
def test_get_project_with_id_negative():
    invalid_id = "invalid-id-123"
    resp = api.get_project_with_id(invalid_id)
    assert resp.status_code == 404


# изменение названия проекта
def test_edit_project_positive():
    title = 'Project_Test'
    data = api.create_project(title, users)
    result = data.json()
    project_id = result['id']

    api.edit_project(project_id, False, 'Edited_Project_Test')

    edited = api.get_project_with_id(project_id)
    assert edited.status_code == 200
    edited = edited.json()
    assert edited['title'] == 'Edited_Project_Test'
    # удаляем созданный проект
    api.edit_project(project_id, True, 'Del_Project_Test')


# изменение названия проекта с несуществующим id
def test_edit_project_negative():
    project_id = 'invalid-id-123456'
    resp = api.edit_project(project_id, False, 'Edited_Project_Test')
    assert resp.status_code == 404
