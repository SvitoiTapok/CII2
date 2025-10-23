%локации
location(pochinki).
location(rozhok).
location(school).
location(yasnaya_polyana).
location(lipovka).
location(severny).
location(mylta).
location(gatka).
location(sosnovka).
location(geprgopol).
location(primorsk).
%тип оружия.
weapon_type(mv).
weapon_type(sv).
weapon_type(shv).
weapon_type(pp).
weapon_type(sg).
%называние оружия.
weapon_name(m24).
weapon_name(kar98k).
weapon_name(ump).
weapon_name(mp5k).
weapon_name(beryl).
weapon_name(aug).
weapon_name(mini14).
weapon_name(dragunov).
weapon_name(saved_off).
weapon_name(s656).
%оружие(называние, тип).
weapon(m24, sv).
weapon(kar98k, sv).
weapon(ump, pp).
weapon(mp5k, pp).
weapon(beryl, shv).
weapon(aug, shv).
weapon(mini14, mv).
weapon(dragunov, mv).
weapon(savedOff, sg).
weapon(s656, sg).
%опасность локации.
location_dangerous(pochinki, hell).
location_dangerous(rozhok, high).
location_dangerous(school, hell).
location_dangerous(yasnayaPolyana, middle).
location_dangerous(lipovka, low).
location_dangerous(severny, low).
location_dangerous(mylta, low).
location_dangerous(gatka, high).
location_dangerous(sosnovka, middle).
location_dangerous(geprgopol, low).
location_dangerous(primorsk, low).
%расположение локации на карте.
location_disposition(pochinki, center).
location_disposition(rozhok, center).
location_disposition(school, center).
location_disposition(yasnayaPolyana, center).
location_disposition(lipovka, edge).
location_disposition(severny, edge).
location_disposition(mylta, edge).
location_disposition(gatka, edge).
location_disposition(sosnovka, end_of_the_world).
location_disposition(geprgopol, end_of_the_world).
location_disposition(primorsk, end_of_the_world).
%умение, необходимое для использования оружия.
weapon_required_skill(m24, average).
weapon_required_skill(kar98k, average).
weapon_required_skill(ump, low).
weapon_required_skill(mp5k, average).
weapon_required_skill(beryl, high).
weapon_required_skill(aug, high).
weapon_required_skill(mini14, average).
weapon_required_skill(dragunov, average).
weapon_required_skill(savedOff, low).
weapon_required_skill(s656, low).
%часто появляющиеся оружия на определенной локации.
often_spawned(pochinki, s656).
often_spawned(rozhok, beryl).
often_spawned(school, saved_off).
often_spawned(yasnaya_polyana, mini14).
often_spawned(lipovka, dragunov).
often_spawned(severny, kar98k).
often_spawned(mylta, m24).
often_spawned(gatka, aug).
often_spawned(sosnovka, beryl).
often_spawned(geprgopol, mini14).
often_spawned(primorsk, m24).
%урон оружия в тело.
weapon_body_damage(m24, 51).
weapon_body_damage(kar98k, 52).
weapon_body_damage(ump, 20).
weapon_body_damage(mp5k, 21).
weapon_body_damage(beryl, 27).
weapon_body_damage(aug, 23).
weapon_body_damage(mini14, 21).
weapon_body_damage(dragunov, 33).
weapon_body_damage(savedOff, 70).
weapon_body_damage(s656, 80).
%урон оружия в голову.
weapon_head_damage(m24, 116).
weapon_head_damage(kar98k, 118).
weapon_head_damage(ump, 49).
weapon_head_damage(mp5k, 50).
weapon_head_damage(beryl, 70).
weapon_head_damage(aug, 65).
weapon_head_damage(mini14, 51).
weapon_head_damage(dragunov, 89).
weapon_head_damage(savedOff, 115).
weapon_head_damage(s656, 130).

%является ли локация опасным метом для приземления
hot_drop(X) :- location_dangerous(X,hell),location_disposition(X,center).
%может ли оружие убить с одного выстрела
can_one_shot(X) :- weapon_head_damage(X, B), B>=100.
%как много выстрелов нужно совершить с оружия чтобы убить игрока в тело
shots_in_body(X, Y) :- weapon_body_damage(X, Z), Y is integer(ceiling(100/Z)).
%оружие для начинающих(требуемый уровень игры маленький или нормальный)
weapon_for_begginners(X):- weapon_required_skill(X, low); weapon_required_skill(X, average).
%хорошая локация близко к центру и не очень опасная
good_camp(X):- (location_disposition(X, center); location_disposition(X, edge)), (location_dangerous(X, low); location_dangerous(X, middle)).