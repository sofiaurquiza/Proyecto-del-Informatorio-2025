create database blog_informatorio;

use blog_informatorio;

create table usuario(
	id int primary key auto_increment not null,
    nombre varchar(50) not null,
    edad int not null,
	usuario datetime default current_timestamp
    );
    
insert into usuario (id, nombre, edad)
values ('1','Rocio','30');
-- ('2','Rosa','29');
-- ('3','Ignacio','30');
-- ('4','Horacio','27');
-- ('5','Fernando','20');

select id, nombre, edad from usuario;