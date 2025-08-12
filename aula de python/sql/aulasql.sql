create database bd_loja;

use bd_loja

create table produto (
id int auto_increment primary key,
nome_produto varchar(50) not null,
marca_produto varchar(30) null,
preco_produto decimal(10,2) not null);

insert into produto (nome_produto, marca_produto, preco_produto) values 
('Camisa', 'Nike', 350.00),
('Blusa', 'Adidas', 250.00),
('Touca', 'MCD', 99.99),
('Boné', 'Lacoste', 199.90),
('Bermuda', 'Nike', 75.35),
('Luva', 'Adidas', 52.00);*/

select * from produto where marca_produto like '%Adi%';

update produto set marca_produto = 'Adidas'
where id = 6;