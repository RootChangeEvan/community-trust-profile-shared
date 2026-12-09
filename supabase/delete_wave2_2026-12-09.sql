-- Deletes Carmel Wave 2 (illustrative) and its 21 stories. Backup: supabase/backup_2026-12-09_wave2.json
-- Undo: supabase/restore_wave2_2026-12-09.sql
begin;
delete from public.ctp_profiles where wave_id = 'bd232da7-4b65-46d6-9791-bc7bc1f5a172';
delete from public.ctp_waves where id = 'bd232da7-4b65-46d6-9791-bc7bc1f5a172' and wave_number = 2;
commit;
select w.wave_number, count(*) as stories from public.ctp_profiles p join public.ctp_waves w on w.id = p.wave_id group by 1 order by 1;
