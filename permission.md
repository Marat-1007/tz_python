# Схема управления ограничениями доступа (RBAC)


## 1. Принципы:
- **Роль** — набор прав (например: `admin`, `user`, `moderator`)
- **Пользователь** имеет **одну или несколько ролей**
- **Право** — доступ к конкретному ресурсу/действию (например: `users:delete`, `profile:edit`)
- Доступ проверяется: **"Есть ли у роли пользователя нужное право?"**

---

## 2. Таблицы в БД (`project` schema)

### `roles` — Роли
```sql
CREATE TABLE project.roles (
    id_role SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    description TEXT
);
```
### `permissions` — Права
```sql

CREATE TABLE project.permissions (
    id_permission SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    description TEXT
);
```
### `role_permissions` — Связь ролей и прав
```sql

CREATE TABLE project.role_permissions (
    id_role INTEGER REFERENCES project.roles(id_role) ON DELETE CASCADE,
    id_permission INTEGER REFERENCES project.permissions(id_permission) ON DELETE CASCADE,
    PRIMARY KEY (id_role, id_permission)
);
```
### `user_roles` — Связь пользователей и ролей
```sql
CREATE TABLE project.user_roles (
    id_user INTEGER REFERENCES project.users(id_user) ON DELETE CASCADE,
    id_role INTEGER REFERENCES project.roles(id_role) ON DELETE CASCADE,
    PRIMARY KEY (id_user, id_role)
);


-- Роли
INSERT INTO project.roles (name, description) VALUES
('admin', 'Полный доступ'),
('user', 'Обычный пользователь'),
('moderator', 'Модератор контента');

-- Права
INSERT INTO project.permissions (name, description) VALUES
('users:delete', 'Удаление пользователей'),
('users:view', 'Просмотр пользователей'),
('profile:edit', 'Редактирование своего профиля'),
('profile:view', 'Просмотр своего профиля'),
('admin:panel', 'Доступ к админке'),
('roles:manage', 'Управление ролями и правами');

-- Роли ↔ Права
INSERT INTO project.role_permissions (id_role, id_permission)
SELECT r.id_role, p.id_permission
FROM project.roles r, project.permissions p
WHERE (r.name, p.name) IN (
    ('admin', 'users:delete'),
    ('admin', 'users:view'),
    ('admin', 'profile:edit'),
    ('admin', 'profile:view'),
    ('admin', 'admin:panel'),
    ('admin', 'roles:manage'),
    ('user', 'profile:edit'),
    ('user', 'profile:view'),
    ('moderator', 'users:view'),
    ('moderator', 'profile:view')
);

-- Пользователи → Роли
-- admin: id_user = 1
-- user: id_user = 2
-- moderator: id_user = 3
INSERT INTO project.user_roles (id_user, id_role)
SELECT u.id_user, r.id_role
FROM project.users u, project.roles r
WHERE (u.email, r.name) IN (
    ('admin@example.com', 'admin'),
    ('user@example.com', 'user'),
    ('moderator@example.com', 'moderator')
);