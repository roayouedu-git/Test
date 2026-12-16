// 그누보드 옛 주소(/bbs/board.php?bo_table=..&wr_id=..) → 새 주소 301 이동
// _redirects는 쿼리스트링을 못 읽어서 함수로 처리. 매핑은 legacy-map.json에 추가.
import map from '../../legacy-map.json';
export function onRequest({ request }) {
  const u = new URL(request.url);
  const t = u.searchParams.get('bo_table') || '', id = u.searchParams.get('wr_id');
  const to = (id && map[`${t}:${id}`]) || map[t] || '/';
  return Response.redirect(new URL(to, u.origin).toString(), 301);
}
